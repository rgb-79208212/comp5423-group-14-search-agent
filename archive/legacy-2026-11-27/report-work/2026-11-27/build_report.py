from __future__ import annotations

from pathlib import Path

from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.shapes import Drawing, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    Image,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "output" / "pdf"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_PDF = OUTPUT_DIR / "Experimental_Evaluation_and_Reporting_Report.pdf"
ASSET_DIR = ROOT / "work_report" / "assets"

PAGE_WIDTH, PAGE_HEIGHT = A4
LEFT_MARGIN = 18 * mm
RIGHT_MARGIN = 18 * mm
TOP_MARGIN = 22 * mm
BOTTOM_MARGIN = 18 * mm
CONTENT_WIDTH = PAGE_WIDTH - LEFT_MARGIN - RIGHT_MARGIN

NAVY = colors.HexColor("#17324D")
BLUE = colors.HexColor("#2E6F95")
TEAL = colors.HexColor("#2B7A78")
LIGHT_BLUE = colors.HexColor("#EAF2F7")
PALE_TEAL = colors.HexColor("#E8F3F1")
PALE_GOLD = colors.HexColor("#FBF4E4")
MID_GREY = colors.HexColor("#5E6B75")
LIGHT_GREY = colors.HexColor("#E7EBEE")
VERY_LIGHT_GREY = colors.HexColor("#F5F7F8")
RULE_GREY = colors.HexColor("#CBD3D8")
TEXT = colors.HexColor("#202A31")
WHITE = colors.white


FONT, FONT_BOLD = "Helvetica", "Helvetica-Bold"
FONT_MONO = "Courier"


def paragraph_style(
    name: str,
    *,
    font_name: str = FONT,
    font_size: float = 9.3,
    leading: float = 13.4,
    text_color=TEXT,
    alignment=TA_JUSTIFY,
    space_before: float = 0,
    space_after: float = 5,
    left_indent: float = 0,
    right_indent: float = 0,
    first_line_indent: float = 0,
    keep_with_next: bool = False,
) -> ParagraphStyle:
    return ParagraphStyle(
        name=name,
        fontName=font_name,
        fontSize=font_size,
        leading=leading,
        textColor=text_color,
        alignment=alignment,
        spaceBefore=space_before,
        spaceAfter=space_after,
        leftIndent=left_indent,
        rightIndent=right_indent,
        firstLineIndent=first_line_indent,
        keepWithNext=keep_with_next,
        allowWidows=0,
        allowOrphans=0,
    )


styles = getSampleStyleSheet()
TITLE = paragraph_style(
    "Title",
    font_name=FONT_BOLD,
    font_size=24,
    leading=28,
    text_color=NAVY,
    alignment=TA_LEFT,
    space_after=8,
)
SUBTITLE = paragraph_style(
    "Subtitle",
    font_name=FONT_BOLD,
    font_size=10,
    leading=14,
    text_color=BLUE,
    alignment=TA_LEFT,
    space_after=2,
)
BYLINE = paragraph_style(
    "Byline",
    font_name=FONT,
    font_size=9.1,
    leading=13,
    text_color=MID_GREY,
    alignment=TA_LEFT,
    space_after=0,
)
ABSTRACT = paragraph_style(
    "Abstract",
    font_size=8.9,
    leading=12.9,
    text_color=TEXT,
    space_after=0,
)
SECTION = paragraph_style(
    "Section",
    font_name=FONT_BOLD,
    font_size=15.2,
    leading=18.5,
    text_color=NAVY,
    alignment=TA_LEFT,
    space_before=10,
    space_after=5,
    keep_with_next=True,
)
SUBSECTION = paragraph_style(
    "Subsection",
    font_name=FONT_BOLD,
    font_size=10.7,
    leading=14.5,
    text_color=BLUE,
    alignment=TA_LEFT,
    space_before=7,
    space_after=3,
    keep_with_next=True,
)
BODY = paragraph_style("Body")
BODY_FIRST = paragraph_style("BodyFirst", first_line_indent=0)
BULLET = paragraph_style(
    "Bullet",
    font_size=9.1,
    leading=12.8,
    space_after=2,
    alignment=TA_LEFT,
)
SMALL = paragraph_style(
    "Small",
    font_size=7.7,
    leading=10.3,
    text_color=MID_GREY,
    alignment=TA_LEFT,
    space_after=4,
)
CAPTION = paragraph_style(
    "Caption",
    font_name=FONT_BOLD,
    font_size=8.1,
    leading=10.8,
    text_color=NAVY,
    alignment=TA_LEFT,
    space_before=3,
    space_after=2,
    keep_with_next=True,
)
CAPTION_BODY = paragraph_style(
    "CaptionBody",
    font_size=7.7,
    leading=10.1,
    text_color=MID_GREY,
    alignment=TA_LEFT,
    space_after=5,
)
TABLE_HEADER = paragraph_style(
    "TableHeader",
    font_name=FONT_BOLD,
    font_size=7.2,
    leading=8.8,
    text_color=WHITE,
    alignment=TA_LEFT,
    space_after=0,
)
TABLE_HEADER_CENTER = paragraph_style(
    "TableHeaderCenter",
    font_name=FONT_BOLD,
    font_size=7.2,
    leading=8.8,
    text_color=WHITE,
    alignment=TA_CENTER,
    space_after=0,
)
TABLE_CELL = paragraph_style(
    "TableCell",
    font_size=7.3,
    leading=9.2,
    alignment=TA_LEFT,
    space_after=0,
)
TABLE_CELL_CENTER = paragraph_style(
    "TableCellCenter",
    font_size=7.3,
    leading=9.2,
    alignment=TA_CENTER,
    space_after=0,
)
TABLE_CELL_RIGHT = paragraph_style(
    "TableCellRight",
    font_size=7.3,
    leading=9.2,
    alignment=TA_RIGHT,
    space_after=0,
)
CALLOUT_LABEL = paragraph_style(
    "CalloutLabel",
    font_name=FONT_BOLD,
    font_size=7.7,
    leading=10,
    text_color=TEAL,
    alignment=TA_LEFT,
    space_after=2,
)
CALLOUT_TEXT = paragraph_style(
    "CalloutText",
    font_size=8.6,
    leading=12.2,
    alignment=TA_LEFT,
    space_after=0,
)
QUOTE = paragraph_style(
    "Quote",
    font_size=9.4,
    leading=13.4,
    text_color=NAVY,
    alignment=TA_LEFT,
    left_indent=4,
    right_indent=4,
    space_after=0,
)


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states: list[dict] = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_footer(total_pages)
            super().showPage()
        super().save()

    def _draw_footer(self, total_pages: int) -> None:
        self.saveState()
        self.setStrokeColor(RULE_GREY)
        self.setLineWidth(0.55)
        self.line(LEFT_MARGIN, 13 * mm, PAGE_WIDTH - RIGHT_MARGIN, 13 * mm)
        self.setFont(FONT, 7)
        self.setFillColor(MID_GREY)
        self.drawString(LEFT_MARGIN, 8.5 * mm, "COMP5423  |  Group 14  |  27 November 2026")
        self.drawRightString(
            PAGE_WIDTH - RIGHT_MARGIN,
            8.5 * mm,
            f"{self._pageNumber} / {total_pages}",
        )
        self.restoreState()


def draw_first_page(canvas_obj: canvas.Canvas, doc) -> None:
    canvas_obj.saveState()
    canvas_obj.setFillColor(NAVY)
    canvas_obj.rect(0, PAGE_HEIGHT - 9 * mm, PAGE_WIDTH, 9 * mm, stroke=0, fill=1)
    canvas_obj.setFillColor(TEAL)
    canvas_obj.rect(0, PAGE_HEIGHT - 10.4 * mm, PAGE_WIDTH, 1.4 * mm, stroke=0, fill=1)
    canvas_obj.restoreState()


def draw_later_pages(canvas_obj: canvas.Canvas, doc) -> None:
    canvas_obj.saveState()
    canvas_obj.setFont(FONT_BOLD, 7.2)
    canvas_obj.setFillColor(NAVY)
    canvas_obj.drawString(LEFT_MARGIN, PAGE_HEIGHT - 12.2 * mm, "EXPERIMENTAL EVALUATION AND REPORTING")
    canvas_obj.setFont(FONT, 7.2)
    canvas_obj.setFillColor(MID_GREY)
    canvas_obj.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, PAGE_HEIGHT - 12.2 * mm, "COMP5423  |  GROUP 14")
    canvas_obj.setStrokeColor(RULE_GREY)
    canvas_obj.setLineWidth(0.55)
    canvas_obj.line(LEFT_MARGIN, PAGE_HEIGHT - 14.2 * mm, PAGE_WIDTH - RIGHT_MARGIN, PAGE_HEIGHT - 14.2 * mm)
    canvas_obj.restoreState()


def section(number: str, title: str) -> Paragraph:
    return Paragraph(f"{number}&nbsp;&nbsp;{title}", SECTION)


def subsection(number: str, title: str) -> Paragraph:
    return Paragraph(f"{number}&nbsp;&nbsp;{title}", SUBSECTION)


def p(text: str, style=BODY) -> Paragraph:
    return Paragraph(text, style)


def bullets(items: list[str]) -> KeepTogether:
    return KeepTogether(
        [
            Paragraph(f"&#8226;&nbsp;&nbsp;{item}", BULLET)
            for item in items
        ]
    )


def make_table(
    data: list[list[str]],
    widths: list[float],
    *,
    center_columns: set[int] | None = None,
    right_columns: set[int] | None = None,
    repeat_rows: int = 1,
) -> Table:
    center_columns = center_columns or set()
    right_columns = right_columns or set()
    converted: list[list[Paragraph]] = []
    for row_index, row in enumerate(data):
        converted_row: list[Paragraph] = []
        for col_index, value in enumerate(row):
            if row_index == 0:
                style = TABLE_HEADER_CENTER if col_index in center_columns else TABLE_HEADER
            elif col_index in right_columns:
                style = TABLE_CELL_RIGHT
            elif col_index in center_columns:
                style = TABLE_CELL_CENTER
            else:
                style = TABLE_CELL
            converted_row.append(Paragraph(str(value), style))
        converted.append(converted_row)

    table = Table(
        converted,
        colWidths=widths,
        repeatRows=repeat_rows,
        hAlign="LEFT",
        spaceBefore=4,
        spaceAfter=4,
    )
    command = [
        ("BACKGROUND", (0, 0), (-1, 0), colors.black),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("BACKGROUND", (0, 1), (-1, -1), WHITE),
        ("TEXTCOLOR", (0, 1), (-1, -1), colors.black),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.2),
        ("LINEBELOW", (0, 0), (-1, 0), 0.7, colors.black),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, colors.black),
        ("BOX", (0, 0), (-1, -1), 0.7, colors.black),
    ]
    table.setStyle(TableStyle(command))
    return table


def callout(label: str, text: str, fill_color=PALE_TEAL) -> Table:
    inner = [
        Paragraph(label.upper(), CALLOUT_LABEL),
        Paragraph(text, CALLOUT_TEXT),
    ]
    box = Table([[inner]], colWidths=[CONTENT_WIDTH], hAlign="LEFT")
    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), fill_color),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#B8D4D1")),
                ("LINEBEFORE", (0, 0), (0, -1), 3, TEAL),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return box


def figure_image(path: Path, width: float, height: float, *, border: bool = True) -> Table:
    image = Image(str(path), width=width, height=height)
    frame = Table([[image]], colWidths=[CONTENT_WIDTH], hAlign="LEFT")
    style = [
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]
    if border:
        style.extend(
            [
                ("BOX", (0, 0), (-1, -1), 0.5, RULE_GREY),
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    frame.setStyle(TableStyle(style))
    return frame


def result_chart() -> Drawing:
    categories = ["E1", "E2", "E2b", "E4", "E5", "E6", "E7"]
    em_values = [55.0, 46.0, 54.0, 57.0, 53.0, 51.0, 55.0]
    token_values = [50.092, 61.989, 53.601, 99.750, 49.775, 74.307, 57.171]

    width, height = 500, 180
    drawing = Drawing(width, height)

    def make_chart(x: float, y: float, data, y_max: float, title: str, label_format: str):
        chart = VerticalBarChart()
        chart.x = x
        chart.y = y
        chart.width = 210
        chart.height = 125
        chart.data = [data]
        chart.categoryAxis.categoryNames = categories
        chart.categoryAxis.labels.fontName = FONT
        chart.categoryAxis.labels.fontSize = 6.8
        chart.categoryAxis.labels.dy = -3
        chart.categoryAxis.strokeColor = RULE_GREY
        chart.categoryAxis.labels.fillColor = MID_GREY
        chart.valueAxis.valueMin = 0
        chart.valueAxis.valueMax = y_max
        chart.valueAxis.valueStep = y_max / 4
        chart.valueAxis.labels.fontName = FONT
        chart.valueAxis.labels.fontSize = 6.6
        chart.valueAxis.labels.fillColor = MID_GREY
        chart.valueAxis.gridStrokeColor = LIGHT_GREY
        chart.valueAxis.gridStrokeWidth = 0.45
        chart.valueAxis.visibleGrid = True
        chart.valueAxis.strokeColor = RULE_GREY
        chart.bars[0].fillColor = colors.HexColor("#2E6F95") if title == "EM (%)" else colors.HexColor("#2B7A78")
        chart.bars[0].strokeColor = chart.bars[0].fillColor
        chart.barWidth = 12
        chart.groupSpacing = 8
        chart.barLabels.nudge = 7
        chart.barLabels.fontName = FONT
        chart.barLabels.fontSize = 6.2
        chart.barLabels.fillColor = TEXT
        chart.barLabelFormat = label_format
        drawing.add(chart)
        drawing.add(
            String(
                x + 66,
                y + 138,
                title,
                fontName=FONT_BOLD,
                fontSize=8.2,
                fillColor=NAVY,
            )
        )

    make_chart(20, 24, em_values, 64, "EM (%)", "%.0f")
    make_chart(270, 24, token_values, 100, "Average tokens (thousands)", "%.1fk")
    return drawing


def add_header_and_intro(story: list) -> None:
    story.append(Spacer(1, 2.5 * mm))
    story.append(p("Experimental Evaluation and Reporting for a Skill-Augmented Search Agent", TITLE))
    story.append(
        p(
            "GROUP 14&nbsp;&nbsp;|&nbsp;&nbsp;COMP5423 NATURAL LANGUAGE PROCESSING",
            SUBTITLE,
        )
    )
    story.append(
        p(
            "Mao Hanlu&nbsp;&nbsp;|&nbsp;&nbsp;Hong Kong&nbsp;&nbsp;|&nbsp;&nbsp;27 November 2026",
            BYLINE,
        )
    )
    story.append(Spacer(1, 4 * mm))
    story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=0, spaceAfter=7))

    abstract_box = Table(
        [
            [
                Paragraph(
                    "<b>ABSTRACT</b>",
                    paragraph_style(
                        "AbstractLabel",
                        font_name=FONT_BOLD,
                        font_size=7.7,
                        leading=10,
                        text_color=TEAL,
                        alignment=TA_LEFT,
                        space_after=0,
                    ),
                ),
                Paragraph(
                    "This report documents the experimental, analytical, and reporting work completed "
                    "for Group 14. The evaluated system is a multi-step search agent for a fixed corpus "
                    "of 100,195 documents. Seven validation configurations were completed over 100 "
                    "labelled questions, and a 100-record prediction file was checked for the unlabelled "
                    "test set. The complete configuration reached 55.0% normalized exact match with "
                    "12.39 tool calls and 57,170.9 tokens per question. Context management reduced "
                    "validation token use by 42.69% relative to the no-context baseline, while exact "
                    "match changed from 57.0% to 55.0%. Automatic skill selection reached two percentage "
                    "points above the no-skill configuration but used more calls and tokens. The test "
                    "file passed schema validation; nine empty answers remain an explicit risk. The work "
                    "produced an auditable chain from raw trajectories and summary files to reported "
                    "tables, figures, interpretation, and handover checks.",
                    ABSTRACT,
                ),
            ]
        ],
        colWidths=[45, CONTENT_WIDTH - 45],
        hAlign="LEFT",
    )
    abstract_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#B8CAD6")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.append(abstract_box)
    story.append(Spacer(1, 4 * mm))


def add_context(story: list) -> None:
    story.append(section("1", "Project Context"))
    story.append(
        p(
            "BrowseComp-Plus evaluates deep search over a fixed collection of 100,195 web documents. "
            "The live web is unavailable, so a successful response depends on locating evidence inside "
            "the supplied corpus and connecting it across multiple steps. The questions can contain "
            "indirect clues, ambiguous entities, or wording that differs from the source documents. "
            "These conditions motivate an agent that can search repeatedly, inspect documents, revise "
            "its query, and check evidence before answering.",
        )
    )
    story.append(
        p(
            "The project implementation exposes BM25S, BGE-base-en-v1.5, and Qwen3-Embedding-0.6B "
            "through one search tool and combines their ranked lists with weighted reciprocal rank "
            "fusion. <font name='Courier'>open_doc</font> and "
            "<font name='Courier'>find_in_doc</font> support evidence inspection, while "
            "<font name='Courier'>load_skill</font> supplies reusable search procedures at runtime. "
            "DeepSeek-V4-Flash selects actions in a function-calling loop, and a structured state "
            "controls evidence, recent turns, and prompt size. Three skills address multi-clue "
            "decomposition, entity disambiguation, and search recovery.",
        )
    )
    story.append(
        callout(
            "Expansion point",
            "The paragraphs above provide only the context needed to interpret the evaluation. "
            "Implementation-oriented sections can be expanded from the project source and team "
            "handover materials without changing the experimental results reported below.",
            LIGHT_BLUE,
        )
    )
    story.append(Spacer(1, 2.5 * mm))
    story.append(
        figure_image(
            ASSET_DIR / "system-flowchart.png",
            CONTENT_WIDTH - 6,
            (CONTENT_WIDTH - 6) * 413.49 / 516.77,
        )
    )
    story.append(Paragraph("Figure 1. System workflow used in the evaluated project.", CAPTION))
    story.append(
        p(
            "The diagram shows the path from question input to the function-calling loop, the four tool "
            "types, structured state updates, and context pruning. Internal retrieval fusion remains "
            "behind the single search action visible to the agent.",
            CAPTION_BODY,
        )
    )


def add_scope(story: list) -> None:
    story.append(section("2", "Work Scope"))
    story.append(
        p(
            "The work reported here covers the experimental and reporting stages of the Group 14 "
            "project. It begins after the search-agent implementation was made available and ends "
            "with the verification of the prediction file, the interpretation of the validation "
            "results, and the preparation of the project report. The system itself is treated as the "
            "object of evaluation; code ownership is not claimed in this report.",
        )
    )
    story.append(
        callout(
            "Work boundary",
            "The contribution centers on experiment operation, result integrity, analysis, report "
            "composition, figure preparation, and submission checks. It does not include the design "
            "or implementation of the retrieval, tool, context-management, skill, or interface modules.",
            PALE_GOLD,
        )
    )
    story.append(Spacer(1, 3.5 * mm))

    scope_data = [
        ["Area", "Work completed", "Concrete output"],
        [
            "Experiment operation",
            "Organized and ran the formal test prediction task, seven validation configurations, and "
            "targeted skill checks. Preserved generated trajectories and summary files.",
            "One 100-record test file; seven 100-question validation runs; controlled skill traces.",
        ],
        [
            "Evidence control",
            "Checked record counts, identifiers, tool-call totals, token totals, empty answers, and "
            "configuration labels before using results in the report.",
            "Validated submission file; reconciled summary statistics; recorded anomalies.",
        ],
        [
            "Analysis and writing",
            "Converted raw outputs into comparison tables, measured differences, bounded claims, and "
            "explained the observed trade-offs.",
            "Main results table, result narrative, discussion, and conclusion.",
        ],
        [
            "Report production",
            "Prepared the report structure, integrated evaluation figures, checked numerical "
            "consistency, and produced the Chinese translation of the report text.",
            "Report source and PDF; evaluation figures; translated report text.",
        ],
    ]
    story.append(
        make_table(
            scope_data,
            [24 * mm, 65 * mm, CONTENT_WIDTH - 89 * mm],
            repeat_rows=1,
        )
    )
    story.append(Paragraph("Table 1. Work areas and outputs.", CAPTION))
    story.append(
        p(
            "All reported figures in this document trace to the validation summaries, E7 trajectories, "
            "the formal prediction file, or the local validation scripts. No result was introduced "
            "after the reported analysis or inferred from an unreported run.",
            CAPTION_BODY,
        )
    )


def add_execution(story: list) -> None:
    story.append(section("3", "Experimental Execution and Evidence Control"))
    story.append(subsection("3.1", "Evaluation design"))
    story.append(
        p(
            "The validation set contained 100 labelled questions. The formal test set contained 100 "
            "questions without public reference answers. Both sets used the same implementation and "
            "the same evaluation loop. The model was DeepSeek-V4-Flash with temperature set to 0.0, "
            "a maximum of 12 model decisions, and four workers in the batch runs. No training or "
            "fine-tuning was performed. Tool calls were counted from trajectory events, while token "
            "usage was accumulated from the API response for every model call.",
        )
    )

    config_data = [
        ["Configuration", "Retriever", "Context", "Skill policy"],
        ["E1", "BM25S", "Managed", "Automatic"],
        ["E2", "BGE-base-en-v1.5", "Managed", "Automatic"],
        ["E2b", "Qwen3-Embedding-0.6B", "Managed", "Automatic"],
        ["E4", "Weighted RRF fusion", "Full history", "Automatic"],
        ["E5", "Weighted RRF fusion", "Managed", "Disabled"],
        ["E6", "Weighted RRF fusion", "Managed", "Forced: multi-clue"],
        ["E7", "Weighted RRF fusion", "Managed", "Automatic"],
    ]
    story.append(
        make_table(
            config_data,
            [25 * mm, 54 * mm, 31 * mm, CONTENT_WIDTH - 110 * mm],
            center_columns={0},
        )
    )
    story.append(Paragraph("Table 2. Validation configurations.", CAPTION))
    story.append(
        p(
            "E4 and E7 form the main context-management comparison. E5 and E7 form the main skill-policy "
            "comparison. The single-retriever runs retain both managed context and automatic skill "
            "selection, so their differences from E7 cannot be attributed to retrieval alone.",
            CAPTION_BODY,
        )
    )

    story.append(subsection("3.2", "Run control and anomaly handling"))
    story.append(
        p(
            "Each validation configuration produced both a prediction file and a summary file. Existing "
            "outputs were treated as immutable evidence: rather than editing trajectories, checks were "
            "run against the generated files and discrepancies were documented. The formal test file "
            "was validated for exactly 100 records, unique identifiers, required fields, non-empty "
            "trajectories, tool-count consistency, and token-count consistency.",
        )
    )
    story.append(
        bullets(
            [
                "The complete forced-skill run required an in-process compatibility adjustment for the "
                "<font name='Courier'>reasoning_content</font> field. The model, retriever, skill files, "
                "and 12-step limit remained unchanged. The condition was recorded so that the result is "
                "not presented as a direct rerun of the original command.",
                "The standalone skill showcase did not trigger any skill. Its four answers were generally "
                "correct, but the empty skill selections were retained as a real observation and were not "
                "used as evidence that automatic selection succeeded.",
                "The entity-disambiguation branch was verified through a controlled interface case. That "
                "case was excluded from aggregate validation metrics because it was not a natural batch "
                "trajectory.",
            ]
        )
    )

    story.append(subsection("3.3", "Submission checks"))
    check_data = [
        ["Check", "Observed result", "What it establishes"],
        [
            "Prediction schema",
            "VALIDATION PASSED; 100 valid records",
            "Required fields, identifiers, and count fields are internally consistent.",
        ],
        [
            "Skill specifications",
            "3 skills passed",
            "Directory and metadata requirements are satisfied.",
        ],
        [
            "Offline tests",
            "12 tests passed",
            "Normalization, context pruning, page alignment, and skill interfaces work locally.",
        ],
        [
            "Hidden-set accuracy",
            "Not available",
            "The validated test file cannot be used to estimate unseen-question performance.",
        ],
    ]
    story.append(
        make_table(
            check_data,
            [31 * mm, 45 * mm, CONTENT_WIDTH - 76 * mm],
            repeat_rows=1,
        )
    )
    story.append(Paragraph("Table 3. Validation evidence and scope.", CAPTION))
    story.append(Spacer(1, 1.8 * mm))
    story.append(
        figure_image(
            ASSET_DIR / "terminal_summary.png",
            CONTENT_WIDTH - 6,
            (CONTENT_WIDTH - 6) * 624 / 1800,
        )
    )
    story.append(
        Paragraph(
            "Figure 2. Local checks for the prediction file, offline tests, and skill specifications.",
            CAPTION,
        )
    )
    story.append(
        p(
            "The summary records the completed structural checks. It supports the validation statements "
            "in this report but does not provide hidden-test accuracy.",
            CAPTION_BODY,
        )
    )


def add_results(story: list) -> None:
    story.append(section("4", "Results and Analysis"))
    story.append(subsection("4.1", "Validation performance"))
    result_data = [
        ["Configuration", "EM (%)", "Calls", "Avg. calls", "Total tokens", "Avg. tokens"],
        ["E1: BM25S", "55.0", "1,190", "11.90", "5,009,199", "50,092.0"],
        ["E2: BGE-base", "46.0", "1,292", "12.92", "6,198,887", "61,988.9"],
        ["E2b: Qwen3", "54.0", "1,177", "11.77", "5,360,046", "53,600.5"],
        ["E4: No context", "57.0", "1,264", "12.64", "9,974,975", "99,749.8"],
        ["E5: No skill", "53.0", "1,057", "10.57", "4,977,508", "49,775.1"],
        ["E6: Forced skill", "51.0", "1,361", "13.61", "7,430,739", "74,307.4"],
        ["E7: Full system", "55.0", "1,239", "12.39", "5,717,095", "57,170.9"],
    ]
    story.append(
        make_table(
            result_data,
            [37 * mm, 18 * mm, 22 * mm, 22 * mm, 30 * mm, CONTENT_WIDTH - 129 * mm],
            center_columns={1, 3, 5},
            right_columns={2, 4},
        )
    )
    story.append(Paragraph("Table 4. Validation results over 100 questions per configuration.", CAPTION))
    story.append(Spacer(1, 2.5 * mm))
    story.append(result_chart())
    story.append(Paragraph("Figure 3. Exact match and average token use by configuration.", CAPTION))
    story.append(
        p(
            "E1 = BM25S; E2 = BGE-base; E2b = Qwen3-Embedding; E4 = no context management; "
            "E5 = no skills; E6 = forced multi-clue skill; E7 = complete configuration.",
            CAPTION_BODY,
        )
    )

    story.append(subsection("4.2", "Component comparisons"))
    diff_data = [
        ["Comparison", "EM change", "Call change", "Token change", "Token change (%)"],
        ["E7 vs. E1", "0.0 pp", "+49", "+707,896", "+14.13"],
        ["E7 vs. E2", "+9.0 pp", "-53", "-481,792", "-7.77"],
        ["E7 vs. E2b", "+1.0 pp", "+62", "+357,049", "+6.66"],
        ["E7 vs. E4", "-2.0 pp", "-25", "-4,257,880", "-42.69"],
        ["E7 vs. E5", "+2.0 pp", "+182", "+739,587", "+14.86"],
        ["E7 vs. E6", "+4.0 pp", "-122", "-1,713,644", "-23.06"],
    ]
    story.append(
        make_table(
            diff_data,
            [33 * mm, 25 * mm, 27 * mm, 31 * mm, CONTENT_WIDTH - 116 * mm],
            center_columns={1, 4},
            right_columns={2, 3},
        )
    )
    story.append(Paragraph("Table 5. Differences from the complete configuration.", CAPTION))
    story.append(
        p(
            "The most reliable component evidence concerns cost. Compared with E4, E7 reduced total "
            "validation token use by 42.69% and average token use by the same percentage, but exact "
            "match decreased by 2.0 percentage points. In the full-system trajectories, the final "
            "context-building step received 3,720,099 raw characters and sent 1,122,149 characters, "
            "a 69.84% reduction. Question 140 illustrates the intended behaviour: raw history grew to "
            "113.0 thousand characters while sent context remained near the 12,000-character budget "
            "after pruning began.",
            BODY,
        )
    )
    story.append(
        p(
            "For skill selection, E7 reached 55.0% EM versus 53.0% for E5, a gain of 2.0 percentage "
            "points, but used 182 more calls and 739,587 more tokens. Forced loading in E6 reached "
            "51.0% EM, so automatic selection was 4.0 percentage points higher and used 122 fewer calls. "
            "These are descriptive comparisons on one validation split, not causal estimates of skill "
            "value.",
        )
    )

    story.append(subsection("4.3", "Formal test record"))
    test_data = [
        ["Measure", "Value"],
        ["Records / unique identifiers", "100 / 100"],
        ["Tool calls", "1,163"],
        ["Average tool calls per question", "11.63"],
        ["Total tokens", "5,217,820"],
        ["Average tokens per question", "52,178.2"],
        ["Empty answers", "9"],
    ]
    story.append(
        make_table(
            test_data,
            [78 * mm, CONTENT_WIDTH - 78 * mm],
            right_columns={1},
        )
    )
    story.append(Paragraph("Table 6. Formal test-file statistics.", CAPTION))
    story.append(
        p(
            "Tool use consisted of 782 <font name='Courier'>search</font> calls, 188 "
            "<font name='Courier'>open_doc</font> calls, 140 <font name='Courier'>find_in_doc</font> "
            "calls, and 53 <font name='Courier'>load_skill</font> calls. Forty-eight records used no "
            "skill, while 52 loaded at least one. One record used both multi-clue and search-recovery "
            "skills, producing 53 skill-loading calls in total.",
        )
    )
    story.append(
        callout(
            "Interpretation constraint",
            "BM25 and E7 both reached 55.0% exact match. The evidence supports the statement that the "
            "three retrieval categories can operate behind one interface; it does not support a claim "
            "that retrieval fusion raised accuracy on this sample.",
            LIGHT_BLUE,
        )
    )


def add_reporting(story: list) -> None:
    story.append(section("5", "Report Preparation and Quality Assurance"))
    story.append(
        p(
            "The report was organized around four questions: what the system does, how the evaluated "
            "configuration was run, what the outputs show, and which conclusions remain outside the "
            "available evidence. This structure prevented implementation detail from overpowering the "
            "experimental contribution while retaining enough method information to interpret the "
            "numbers.",
        )
    )

    story.append(subsection("5.1", "Numerical reconciliation"))
    story.append(
        p(
            "Every table was rebuilt from the seven summary files rather than transcribed from prose. "
            "The report distinguishes token reduction from character reduction: 42.69% describes "
            "total validation tokens relative to E4, whereas 69.84% describes final-step characters "
            "within E7. It also distinguishes the formal test totals from the E7 validation totals: "
            "1,163 tool calls belong to the 100 test records, while 1,239 calls belong to the E7 "
            "validation run.",
        )
    )
    story.append(
        bullets(
            [
                "Checked each configuration label against its command and summary file.",
                "Checked that percentages, calls, and token totals remained consistent across tables, "
                "discussion, and conclusion.",
                "Separated one-run descriptive evidence from claims about general model behaviour.",
                "Recorded the nine empty formal-test answers as a submission risk rather than omitting "
                "the observation.",
            ]
        )
    )

    story.append(subsection("5.2", "Figures and traceability"))
    story.append(
        p(
            "The report uses a result comparison chart and a context-growth case because they expose "
            "different parts of the evaluation. The comparison chart shows that lower token cost did "
            "not imply higher accuracy. The question-140 curve shows how sent context is bounded while "
            "raw history continues to grow. The underlying values were kept in tabular data files and "
            "checked against the trajectories before the figures were integrated.",
        )
    )

    story.append(subsection("5.3", "Claim calibration"))
    claim_data = [
        ["Supported statement", "Statement avoided"],
        [
            "E7 and BM25 reached the same exact match on this split.",
            "Retrieval fusion improved accuracy.",
        ],
        [
            "Context management substantially reduced token use and lowered EM by 2.0 pp.",
            "Context management improved both efficiency and accuracy.",
        ],
        [
            "Automatic skill selection was 2.0 pp above the no-skill configuration.",
            "The skill made difficult questions easier.",
        ],
        [
            "The controlled entity case exercised the disambiguation branch.",
            "Entity disambiguation triggered naturally in the batch run.",
        ],
        [
            "The test file passed structural validation.",
            "The model achieved 55.0% on the hidden test set.",
        ],
    ]
    story.append(
        make_table(
            claim_data,
            [CONTENT_WIDTH / 2, CONTENT_WIDTH / 2],
        )
    )
    story.append(Paragraph("Table 7. Evidence-bounded claims used in the report.", CAPTION))


def add_limitations(story: list) -> None:
    story.append(section("6", "Limitations and Handover"))
    story.append(
        p(
            "The validation set contains 100 questions, so a one-question change equals one percentage "
            "point in exact match. Each configuration was run once, and all results come from one "
            "model, one prompt, and one temperature setting. No uncertainty interval or repeated-run "
            "variance is available.",
        )
    )
    limitation_data = [
        ["Issue", "Effect on interpretation", "Handover action"],
        [
            "No matched fusion-only run",
            "The effect of fusion is confounded with other full-system components.",
            "Fix context and skill policy, vary only retrieval, and use a new run tag.",
        ],
        [
            "Hidden test answers unavailable",
            "The formal test file supports format checks, not accuracy estimation.",
            "Keep the format audit separate from all performance claims.",
        ],
        [
            "Nine empty test answers",
            "These answers cannot match a non-empty reference under normalized EM.",
            "Trace the affected trajectories before any auditable regeneration.",
        ],
        [
            "Entity skill absent from batch",
            "Controlled evidence does not establish natural trigger frequency.",
            "Report the branch test separately from aggregate results.",
        ],
        [
            "Small single-run validation",
            "Component differences may not generalize across models or prompts.",
            "Repeat runs and report dispersion before stronger claims.",
        ],
    ]
    story.append(
        make_table(
            limitation_data,
            [42 * mm, 62 * mm, CONTENT_WIDTH - 104 * mm],
        )
    )
    story.append(Paragraph("Table 8. Limitations and practical handover.", CAPTION))
    story.append(
        p(
            "Two project-level items remain outside the completed analytical and reporting work: the "
            "user-interface chapter requires its final explanatory text and screenshot placement, and "
            "the contribution declaration requires the team-approved allocation and signatures. These "
            "items should be completed from verified project evidence before any collective submission.",
        )
    )


def add_conclusion(story: list) -> None:
    story.append(section("7", "Conclusion"))
    story.append(
        p(
            "The completed work established a reproducible evidence path from experiment outputs to "
            "the project report. Seven validation configurations and one formal prediction task were "
            "checked, summarized, and interpreted with explicit limits. The main empirical findings are "
            "a 42.69% token reduction from context management with a 2.0-point exact-match decrease, "
            "a 2.0-point exact-match difference between automatic and disabled skills, and parity "
            "between the complete system and BM25 on this validation split. The formal test file passed "
            "structural validation, while nine empty answers and the absence of hidden reference "
            "answers prevent any accuracy claim.",
        )
    )
    story.append(
        p(
            "The reporting work therefore contributes more than a description of aggregate numbers. It "
            "preserves the experimental provenance, separates measured effects from plausible "
            "explanations, and makes the unresolved conditions visible enough for another team member "
            "to verify or extend the evaluation.",
        )
    )

    story.append(Spacer(1, 5 * mm))
    story.append(
        callout(
            "Key takeaway",
            "The strongest result is a quantified efficiency trade-off, not an unsupported accuracy "
            "gain. This distinction guided both the analysis and the wording of the project report.",
            PALE_TEAL,
        )
    )


def build() -> None:
    doc = BaseDocTemplate(
        str(OUTPUT_PDF),
        pagesize=A4,
        leftMargin=LEFT_MARGIN,
        rightMargin=RIGHT_MARGIN,
        topMargin=TOP_MARGIN,
        bottomMargin=BOTTOM_MARGIN,
        title="Experimental Evaluation and Reporting for a Skill-Augmented Search Agent",
        author="Mao Hanlu",
        subject="Group 14 project evaluation and reporting",
        creator="Codex",
    )
    frame = Frame(
        LEFT_MARGIN,
        BOTTOM_MARGIN,
        CONTENT_WIDTH,
        PAGE_HEIGHT - TOP_MARGIN - BOTTOM_MARGIN,
        id="main",
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )
    doc.addPageTemplates(
        [
            PageTemplate(
                id="First",
                frames=[frame],
                onPage=draw_first_page,
                autoNextPageTemplate="Later",
            ),
            PageTemplate(
                id="Later",
                frames=[frame],
                onPage=draw_later_pages,
            ),
        ]
    )

    story: list = []
    add_header_and_intro(story)
    add_context(story)
    add_scope(story)
    add_execution(story)
    add_results(story)
    add_reporting(story)
    add_limitations(story)
    add_conclusion(story)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(OUTPUT_PDF)


if __name__ == "__main__":
    build()
