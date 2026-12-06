from __future__ import annotations

import operator


def clean_chat_data(messages: dict) -> list[dict]:
    cleaned_messages = [
        {
            'body': message.get('text', {}).get('body'),
            'from': message.get('from'),
            'to': message.get('to'),
            'timestamp': message['timestamp'],
        } for message in messages.values()
        if message.get('type') is not None and message.get('text') is not None
    ]
    return cleaned_messages


def find_message_chain(messages: dict, message_id: str) -> list[dict]:
    """
    Finds a message chain based on message IDs in a context field, starting from the specified message ID.

    Args:
        messages (dict): A dictionary containing all messages.
        message_id (str): The ID of the message from which to start the chain.

    Returns:
        list[dict]: A list of dictionaries representing the message chain, ordered from the first message to the
            specified one. The chain stops at a message that is missing, is not a text (both left out) or is already
            in it (a reply loop).
    """
    chain = []
    seen = set()
    while message_id in messages and message_id not in seen:
        seen.add(message_id)
        message = messages[message_id]
        if message.get('type') != 'text':
            break
        chain.append({
            'body': message['text']['body'],
            'from': message.get('from'),
            'to': message.get('to'),
            'timestamp': message['timestamp'],
        })
        if 'context' not in message:
            break
        context = message['context']
        message_id = context.get('id', context.get('message_id'))
    return chain[::-1]


COMPARISONS = {
    '==': operator.eq, '!=': operator.ne, '>': operator.gt, '<': operator.lt, '>=': operator.ge, '<=': operator.le,
}


def message_matches(message: dict, field: str, comparison: str, value: str | float) -> bool:
    # A float on either side makes the other a float too. A missing field, or a value that is not a number when it
    # has to be one (text that is not a number, or None), does not match.
    if field not in message:
        return False
    message_value = message[field]
    try:
        if isinstance(value, float) and not isinstance(message_value, float):
            message_value = float(message_value)
        if isinstance(message_value, float) and not isinstance(value, float):
            value = float(value)
    except (ValueError, TypeError):
        return False
    return comparison in COMPARISONS and COMPARISONS[comparison](message_value, value)
