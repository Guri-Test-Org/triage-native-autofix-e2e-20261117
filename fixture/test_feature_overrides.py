import unittest
from feature_overrides import overlay


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            overlay({'a':{'x':1,'y':2}}, {'a':{'x':None}}),
            {'a': {'y': 2}},
        )

    def test_boundary(self):
        self.assertEqual(
            overlay({'x':[1]}, {'x':[]}),
            {'x': []},
        )

    def test_result_does_not_share_mutable_values_with_inputs(self):
        defaults = {
            'inherited': [{'flag': True}],
            'untouched': {'nested': {'items': [1]}},
            'replaced': [0],
        }
        override = {'replaced': [{'items': [2]}]}

        result = overlay(defaults, override)
        self.assertEqual(result, {
            'inherited': [{'flag': True}],
            'untouched': {'nested': {'items': [1]}},
            'replaced': [{'items': [2]}],
        })
        result['inherited'][0]['flag'] = False
        result['untouched']['nested']['items'].append(3)
        result['replaced'][0]['items'].append(4)

        self.assertEqual(defaults['inherited'], [{'flag': True}])
        self.assertEqual(defaults['untouched'], {'nested': {'items': [1]}})
        self.assertEqual(defaults['replaced'], [0])
        self.assertEqual(override, {'replaced': [{'items': [2]}]})

    def test_nested_deletion_applies_to_new_and_replaced_dictionaries(self):
        for defaults in ({}, {'a': 0}):
            with self.subTest(defaults=defaults):
                self.assertEqual(
                    overlay(defaults, {
                        'a': {'drop': None, 'nested': {'drop': None, 'keep': 1}},
                    }),
                    {'a': {'nested': {'keep': 1}}},
                )
