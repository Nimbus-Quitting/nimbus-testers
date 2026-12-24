"""scripts/a11y.py: the accessibility line printed under each screen's element list."""
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import a11y  # noqa: E402

# Android, 1080x2400 at 420 dpi: 1 dp = 2.625 px, so 48 dp = 126 px.
ANDROID_SCREEN = """<hierarchy rotation="0">
<node class="android.widget.FrameLayout" bounds="[0,0][1080,2400]" clickable="false">
  <node class="android.view.View" clickable="true" bounds="[0,0][1080,2400]" />
  <node class="android.widget.ImageButton" clickable="true" content-desc="" text="" bounds="[950,150][1030,230]" />
  <node class="android.widget.Button" clickable="true" text="Send" bounds="[100,600][980,760]" />
  <node class="android.widget.ImageView" clickable="true" content-desc="Edit" bounds="[100,800][163,863]" />
  <node class="android.widget.FrameLayout" clickable="true" bounds="[100,900][400,1100]">
    <node class="android.widget.TextView" text="Row with child text" bounds="[110,910][390,1090]" />
  </node>
  <node class="androidx.recyclerview.widget.RecyclerView" scrollable="true" bounds="[0,1200][1080,2000]">
    <node class="android.widget.LinearLayout" clickable="true" bounds="[0,1200][1080,1260]"><node text="Cut row" bounds="[0,1200][1080,1260]"/></node>
    <node class="android.widget.LinearLayout" clickable="true" bounds="[0,1300][1080,1500]"><node text="Full row" bounds="[0,1300][1080,1500]"/></node>
  </node>
  <node class="android.widget.Switch" checkable="true" clickable="true" text="" bounds="[900,2100][1000,2160]" />
  <node class="android.widget.Button" clickable="true" enabled="false" text="" bounds="[10,2200][60,2250]" />
</node></hierarchy>"""

IOS_SCREEN = [{"type": "Application", "frame": {"x": 0, "y": 0, "width": 375, "height": 667}, "children": [
    {"type": "Button", "AXLabel": "", "frame": {"x": 330, "y": 50, "width": 30, "height": 30}},
    {"type": "Button", "AXLabel": "Back", "frame": {"x": 0, "y": 44, "width": 80, "height": 44}},
    {"type": "Button", "AXLabel": "Close", "frame": {"x": 20, "y": 100, "width": 28, "height": 28}},
    {"type": "Switch", "AXLabel": "", "AXValue": "1", "frame": {"x": 300, "y": 200, "width": 51, "height": 31}},
    {"type": "Cell", "frame": {"x": 0, "y": 300, "width": 375, "height": 44}, "children": [
        {"type": "StaticText", "AXLabel": "Wi-Fi", "frame": {"x": 16, "y": 310, "width": 100, "height": 20}}]},
    {"type": "ScrollView", "frame": {"x": 0, "y": 400, "width": 375, "height": 200}, "children": [
        {"type": "Button", "AXLabel": "Half visible", "frame": {"x": 100, "y": 580, "width": 100, "height": 30}}]},
    {"type": "Keyboard", "frame": {"x": 0, "y": 450, "width": 375, "height": 217}, "children": [
        {"type": "Button", "AXLabel": "q", "frame": {"x": 3, "y": 460, "width": 31, "height": 42}}]},
]}]


def ios_app(*children):
    return [{"type": "Application", "frame": {"x": 0, "y": 0, "width": 375, "height": 667}, "children": list(children)}]


def button(label, x, y, w, h, **extra):
    return {"type": "Button", "AXLabel": label, "frame": {"x": x, "y": y, "width": w, "height": h}, **extra}


class AndroidCheck(unittest.TestCase):
    def setUp(self):
        self.line = a11y.android(ET.fromstring(ANDROID_SCREEN), 420, 1080, 2400)

    def test_full_line(self):
        self.assertEqual(self.line, "accessibility check (confirm on the screenshot): "
                         "2 controls with no name at (990,190) (950,2130); "
                         "3 touch targets under 48 dp: 30x30 dp at (990,190), "
                         "\"Edit\" 24x24 dp at (131,831), 38x23 dp at (950,2130)")

    def test_name_can_come_from_a_child(self):
        self.assertNotIn("(250,1000)", self.line)

    def test_skips_full_screen_scrim_disabled_button_and_rows_cut_by_the_list(self):
        for centre in ("(540,1200)", "(35,2225)", "(540,1230)"):
            self.assertNotIn(centre, self.line)

    def test_clean_screen_passes(self):
        clean = ET.fromstring('<hierarchy><node clickable="true" text="OK" bounds="[100,100][500,300]"/></hierarchy>')
        self.assertIsNone(a11y.android(clean, 420, 1080, 2400))

    def test_same_bounds_counted_once(self):
        nested = ET.fromstring('<hierarchy><node clickable="true" bounds="[10,10][60,60]">'
                               '<node clickable="true" bounds="[10,10][60,60]"/></node></hierarchy>')
        self.assertTrue(a11y.android(nested, 160, 1080, 2400).endswith(": 1 control with no name at (35,35)"))

    def test_long_lists_are_shortened(self):
        nodes = "".join(f'<node clickable="true" bounds="[{x},10][{x + 40},50]"/>' for x in range(0, 600, 100))
        line = a11y.android(ET.fromstring(f"<hierarchy>{nodes}</hierarchy>"), 160, 1080, 2400)
        self.assertIn("6 controls with no name at (20,30) (120,30) (220,30) (320,30) and 2 more", line)

    def test_non_positive_density_skips_size_check(self):
        named = ET.fromstring('<hierarchy><node clickable="true" text="OK" bounds="[100,100][500,300]"/></hierarchy>')
        unnamed = ET.fromstring('<hierarchy><node clickable="true" text="" bounds="[100,100][140,140]"/></hierarchy>')
        for bad_density in (0, -160):
            with self.subTest(density=bad_density):
                self.assertIsNone(a11y.android(named, bad_density, 1080, 2400))
                self.assertEqual(
                    a11y.android(unnamed, bad_density, 1080, 2400),
                    "accessibility check (confirm on the screenshot): 1 control with no name at (120,120)",
                )

    def test_non_finite_density_and_invalid_viewport(self):
        named = ET.fromstring('<hierarchy><node clickable="true" text="Send" bounds="[100,600][980,760]"/></hierarchy>')
        unnamed = ET.fromstring('<hierarchy><node clickable="true" text="" bounds="[100,100][140,140]"/></hierarchy>')
        for bad_density in (float("inf"), float("-inf"), float("nan"), True, "420"):
            with self.subTest(density=bad_density):
                self.assertIsNone(a11y.android(named, bad_density, 1080, 2400))
                self.assertEqual(
                    a11y.android(unnamed, bad_density, 1080, 2400),
                    "accessibility check (confirm on the screenshot): 1 control with no name at (120,120)",
                )
        for bad_w, bad_h in ((0, 2400), (1080, -1), (float("nan"), 2400), (1080, float("inf")), (None, 2400)):
            with self.subTest(w=bad_w, h=bad_h):
                self.assertIsNone(a11y.android(unnamed, 420, bad_w, bad_h))
        self.assertIsNone(a11y.android(None, 420, 1080, 2400))

    def test_off_screen_controls_are_ignored(self):
        off_screen = ET.fromstring('<hierarchy><node clickable="true" text="" bounds="[1200,100][1260,160]"/></hierarchy>')
        self.assertIsNone(a11y.android(off_screen, 420, 1080, 2400))

    def test_multiline_labels_are_collapsed_to_one_line(self):
        multiline = ET.fromstring('<hierarchy><node clickable="true" text="Buy&#10;  Now&#13;" bounds="[100,800][163,863]"/></hierarchy>')
        line = a11y.android(multiline, 420, 1080, 2400)
        self.assertEqual(
            line,
            'accessibility check (confirm on the screenshot): 1 touch target under 48 dp: "Buy Now" 24x24 dp at (131,831)',
        )
        self.assertNotIn("\n", line)
        self.assertNotIn("\r", line)


class IosCheck(unittest.TestCase):
    def test_full_line(self):
        self.assertEqual(a11y.ios(IOS_SCREEN, 375, 667), "accessibility check (confirm on the screenshot): "
                         "2 controls with no name at (345,65) (326,216); "
                         "2 touch targets under 44 pt: 30x30 pt at (345,65), \"Close\" 28x28 pt at (34,114)")

    def test_keyboard_keys_are_ignored(self):
        self.assertNotIn("(18,481)", a11y.ios(IOS_SCREEN, 375, 667))

    def test_button_cut_by_a_scroll_view_is_ignored(self):
        self.assertIsNone(a11y.ios(ios_app({"type": "ScrollView", "frame": {"x": 0, "y": 400, "width": 375, "height": 200},
                                            "children": [button("Half", 100, 580, 100, 30)]}), 375, 667))

    def test_disabled_and_off_screen_controls_are_ignored(self):
        self.assertIsNone(a11y.ios(ios_app(button("", 10, 10, 20, 20, enabled=False),
                                           button("", 10, 900, 20, 20)), 375, 667))

    def test_switch_size_is_not_flagged(self):
        line = a11y.ios(ios_app({"type": "Switch", "AXLabel": "Wi-Fi", "frame": {"x": 300, "y": 200, "width": 51, "height": 31}}),
                        375, 667)
        self.assertIsNone(line)

    def test_clean_screen_passes(self):
        self.assertIsNone(a11y.ios(ios_app(button("Continue", 20, 600, 335, 50)), 375, 667))

    def test_malformed_frames_are_ignored(self):
        malformed = [
            {"type": "Button", "AXLabel": "ListFrame", "frame": [0, 0, 20, 20]},
            {"type": "Button", "AXLabel": "NoneWidth", "frame": {"x": 10, "y": 10, "width": None, "height": 20}},
            {"type": "Button", "AXLabel": "NoneX", "frame": {"x": None, "y": 10, "width": 20, "height": 20}},
            {"type": "Button", "AXLabel": "MissingXY", "frame": {"width": 20, "height": 20}},
        ]
        for node in malformed:
            with self.subTest(label=node["AXLabel"]):
                self.assertIsNone(a11y.ios(ios_app(node), 375, 667))
        line = a11y.ios(ios_app(*malformed, button("Close", 20, 100, 28, 28)), 375, 667)
        self.assertEqual(
            line,
            'accessibility check (confirm on the screenshot): 1 touch target under 44 pt: "Close" 28x28 pt at (34,114)',
        )

    def test_non_finite_frames_and_invalid_viewport_are_ignored(self):
        non_finite = [
            {"type": "Button", "AXLabel": "InfW", "frame": {"x": 10, "y": 10, "width": float("inf"), "height": 20}},
            {"type": "Button", "AXLabel": "NanX", "frame": {"x": float("nan"), "y": 10, "width": 20, "height": 20}},
            {"type": "Button", "AXLabel": "NegInfY", "frame": {"x": 10, "y": float("-inf"), "width": 20, "height": 20}},
            {"type": "Button", "AXLabel": "Overflow", "frame": {"x": 1e308, "y": 10, "width": 1e308, "height": 20}},
        ]
        for node in non_finite:
            with self.subTest(label=node["AXLabel"]):
                self.assertIsNone(a11y.ios(ios_app(node), 375, 667))
        line = a11y.ios(ios_app(*non_finite, button("Close", 20, 100, 28, 28)), 375, 667)
        self.assertEqual(
            line,
            'accessibility check (confirm on the screenshot): 1 touch target under 44 pt: "Close" 28x28 pt at (34,114)',
        )
        for bad_w, bad_h in ((0, 667), (375, -1), (float("nan"), 667), (375, float("inf"))):
            with self.subTest(w=bad_w, h=bad_h):
                self.assertIsNone(a11y.ios(ios_app(button("Close", 20, 100, 28, 28)), bad_w, bad_h))

    def test_non_string_fields_and_non_list_children_do_not_crash(self):
        weird = [
            {"type": 123, "AXLabel": 456, "frame": {"x": 10, "y": 10, "width": 20, "height": 20}, "children": 789},
            {"type": "Button", "AXLabel": 999, "title": "Close", "frame": {"x": 20, "y": 100, "width": 28, "height": 28},
             "children": {"type": "Button", "AXLabel": "", "frame": {"x": 10, "y": 10, "width": 20, "height": 20}}},
        ]
        line = a11y.ios(ios_app(*weird), 375, 667)
        self.assertEqual(
            line,
            'accessibility check (confirm on the screenshot): 1 touch target under 44 pt: "Close" 28x28 pt at (34,114)',
        )

    def test_multiline_labels_are_collapsed_to_one_line(self):
        line = a11y.ios(ios_app(button("Save\n  Now\r\n", 20, 100, 28, 28)), 375, 667)
        self.assertEqual(
            line,
            'accessibility check (confirm on the screenshot): 1 touch target under 44 pt: "Save Now" 28x28 pt at (34,114)',
        )
        self.assertNotIn("\n", line)
        self.assertNotIn("\r", line)



# Web, 390x844 CSS px, as scripts/web/browser.py lists them
def el(kind, name, x, y, w, h, inline=False):
    return {"kind": kind, "name": name, "value": "", "x": x, "y": y, "w": w, "h": h, "inline": inline}


class WebCheck(unittest.TestCase):
    def test_full_line(self):
        line = a11y.web([el("button", "", 340, 40, 30, 30), el("button", "Close", 10, 100, 20, 20),
                         el("button", "Buy", 20, 300, 350, 48)], 390, 844)
        self.assertIn("1 control with no name at (355,55)", line)
        self.assertIn('1 touch target under 24 px: "Close" 20x20 px at (20,110)', line)

    def test_link_inside_text_and_text_are_not_flagged(self):
        self.assertIsNone(a11y.web([el("button", "terms", 40, 200, 38, 16, inline=True),
                                    el("text", "", 0, 0, 10, 10)], 390, 844))

    def test_target_cut_by_the_screen_edge_is_ignored(self):
        self.assertIsNone(a11y.web([el("button", "Next", 0, 830, 390, 14)], 390, 844))

    def test_full_page_layer_with_no_name_is_not_flagged(self):
        self.assertIsNone(a11y.web([el("button", "", 0, 0, 390, 844)], 390, 844))

    def test_malformed_non_finite_and_non_positive_elements_are_ignored(self):
        self.assertIsNone(a11y.web(None, 390, 844))
        self.assertIsNone(a11y.web({"kind": "button"}, 390, 844))
        bad = [
            "not-a-dict",
            {"kind": "button"},
            el("button", "Zero", 50, 50, 0, 0),
            el("button", "Neg", 50, 50, -10, 20),
            el("button", "Bool", True, 50, 20, 20),
            el("button", "NanX", float("nan"), 50, 20, 20),
            el("button", "InfW", 50, 50, float("inf"), 20),
            el("button", "Overflow", 1e308, 50, 1e308, 20),
        ]
        self.assertIsNone(a11y.web(bad, 390, 844))
        line = a11y.web(bad + [el("button", "Close", 10, 100, 20, 20)], 390, 844)
        self.assertEqual(
            line,
            'accessibility check (confirm on the screenshot): 1 touch target under 24 px: "Close" 20x20 px at (20,110)',
        )
        for bad_w, bad_h in ((0, 844), (390, -1), (float("nan"), 844), (390, float("inf"))):
            with self.subTest(w=bad_w, h=bad_h):
                self.assertIsNone(a11y.web([el("button", "Close", 10, 100, 20, 20)], bad_w, bad_h))

    def test_off_screen_controls_are_ignored(self):
        self.assertIsNone(a11y.web([
            el("button", "", -100, 50, 30, 30),
            el("button", "", 50, 900, 30, 30),
            el("button", "Tiny", -50, 50, 16, 16),
        ], 390, 844))

    def test_whitespace_non_string_and_multiline_names(self):
        line = a11y.web([
            el("button", "   \n\t ", 50, 50, 40, 40),
            el("button", None, 120, 50, 40, 40),
            el("button", "Buy\n  Now\r\n", 10, 100, 20, 20),
        ], 390, 844)
        self.assertEqual(
            line,
            'accessibility check (confirm on the screenshot): 2 controls with no name at (70,70) (140,70); '
            '1 touch target under 24 px: "Buy Now" 20x20 px at (20,110)',
        )
        self.assertNotIn("\n", line)
        self.assertNotIn("\r", line)

if __name__ == "__main__":
    unittest.main()
