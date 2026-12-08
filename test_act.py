"""The Companies Act text as the site serves it."""
import re
import unittest

import act


class ActTextTest(unittest.TestCase):
    def test_no_chapter_heading_left_on_a_section(self):
        stuck = [s['number'] for s in act.load()['sections']
                 if re.search(r'CHAPTER\s+[IVXLC]+A?\b', s['text'])]
        self.assertEqual(stuck, [])

    def test_no_part_heading_left_on_a_section(self):
        stuck = [s['number'] for s in act.load()['sections']
                 if re.search(r'\bPART\s+[IVX]+\b[^()]{0,120}$', s['text'])]
        self.assertEqual(stuck, [])

    def test_no_heading_fragment_opens_a_section(self):
        # "time director.—(1) Every company..." was the end of "whole-time".
        stuck = [s['number'] for s in act.load()['sections']
                 if re.match(r'[a-z][^()]{0,80}?\s?\.\s?—', s['text'])]
        self.assertEqual(stuck, [])

    def test_glued_sections_were_split_out(self):
        nums = {s['number'] for s in act.load()['sections']}
        self.assertLessEqual({'378I', '378O', '378ZI', '378ZO'}, nums)

    def test_cross_references_to_chapters_survive(self):
        # s.249(1)(e) refers to "Chapter XX" mid-sentence; that must stay.
        s249 = next(s for s in act.load()['sections'] if s['number'] == '249')
        self.assertIn('under Chapter XX of this Act', s249['text'])


class ActSearchTest(unittest.TestCase):
    def test_section_number_comes_first_in_any_spelling(self):
        for q in ('135', 'section 135', 'Sec. 135', 's. 135'):
            hits = act.search(q)
            self.assertEqual((hits[0]['rank'], hits[0]['section']['number']), (0, '135'), q)

    def test_words_find_headings_before_text(self):
        hits = act.search('auditor')
        ranks = [h['rank'] for h in hits]
        self.assertTrue(hits)
        self.assertEqual(ranks, sorted(ranks))
        self.assertTrue(all(act.get_section(h['section']['number']) for h in hits),
                        'search must never surface an unpublished section')

    def test_site_search_stays_shallow(self):
        self.assertTrue(all(h['rank'] <= 1 for h in act.search('company', deep=False)))
        self.assertEqual(act.search('   '), [])


if __name__ == '__main__':
    unittest.main()
