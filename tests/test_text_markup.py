import unittest

from whatsapp_wrapper import core, message_object, text_markup


class TextMarkupTest(unittest.TestCase):
    def test_bold_and_italic_mark_each_line(self):
        self.assertEqual(text_markup.to_bold('one\ntwo'), '*one*\n*two*')
        self.assertEqual(text_markup.to_italic('one\ntwo'), '_one_\n_two_')

    def test_wrap_text_can_wrap_the_whole_text_once(self):
        self.assertEqual(text_markup.wrap_text('one\ntwo', '~', each_line=False), '~one\ntwo~')

    def test_apps_still_import_them_from_core(self):
        self.assertIs(core.to_bold, text_markup.to_bold)
        self.assertIs(core.to_italic, text_markup.to_italic)
        self.assertIs(core.wrap_text, text_markup.wrap_text)

    def test_apps_still_import_message_object_from_core(self):
        self.assertIs(core.MessageObject, message_object.MessageObject)


if __name__ == '__main__':
    unittest.main()
