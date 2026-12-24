"""مولّد تلقائياً — مكتبة accesspdf لـ APL.

مكتبة accesspdf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية accesspdf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACCESSPDF_FUNCS = {
    "اكسيس_بي_دي_اف_إعداد_AI_إعداد": "accesspdf.config.AIConfig",
    "اكسيس_بي_دي_اف_إعداد_اكسيس_PDF_إعداد": "accesspdf.config.AccessPDFConfig",
    "اكسيس_بي_دي_اف_إعداد_اكسيس_PDF_إعداد_حمّل": "accesspdf.config.AccessPDFConfig.load",
    "اكسيس_بي_دي_اف_إعداد_اوتبوت_إعداد": "accesspdf.config.OutputConfig",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_الت_نص_ينتري": "accesspdf.alttext.sidecar.AltTextEntry",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير": "accesspdf.alttext.sidecar.SidecarManager",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير_حمّل": "accesspdf.alttext.sidecar.SidecarManager.load",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير_حمّل_ور_إنشاء": "accesspdf.alttext.sidecar.SidecarManager.load_or_create",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير_ساف": "accesspdf.alttext.sidecar.SidecarManager.save",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير_سيديكار_مسار_فور": "accesspdf.alttext.sidecar.SidecarManager.sidecar_path_for",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف": "accesspdf.alttext.sidecar.SidecarFile",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_ابروفيد_ينتريس": "accesspdf.alttext.sidecar.SidecarFile.approved_entries",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_جلب_ينتري": "accesspdf.alttext.sidecar.SidecarFile.get_entry",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_جلب_ينتري_حسب_يد": "accesspdf.alttext.sidecar.SidecarFile.get_entry_by_id",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_نيدس_ريفيو_ينتريس": "accesspdf.alttext.sidecar.SidecarFile.needs_review_entries",
    "اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_وبسيرت": "accesspdf.alttext.sidecar.SidecarFile.upsert",
    "اكسيس_بي_دي_اف_التيكست_يكستراكت_بريبار_فور_ي": "accesspdf.alttext.extract.prepare_for_ai",
    "اكسيس_بي_دي_اف_التيكست_يكستراكت_يكستراكت_كل_يماجيس": "accesspdf.alttext.extract.extract_all_images",
    "اكسيس_بي_دي_اف_التيكست_يكستراكت_يكستراكت_يماج": "accesspdf.alttext.extract.extract_image",
    "اكسيس_بي_دي_اف_التيكست_ينجيكتور_ينجيكت_الت_نص": "accesspdf.alttext.injector.inject_alt_text",
    "اكسيس_بي_دي_اف_اناليزير_PDF_اناليزير": "accesspdf.analyzer.PDFAnalyzer",
    "اكسيس_بي_دي_اف_اناليزير_PDF_اناليزير_اناليز": "accesspdf.analyzer.PDFAnalyzer.analyze",
    "اكسيس_بي_دي_اف_بروسيسورس_أساس_بروسيسور": "accesspdf.processors.base.Processor",
    "اكسيس_بي_دي_اف_بروسيسورس_أساس_بروسيسور_بروسيس": "accesspdf.processors.base.Processor.process",
    "اكسيس_بي_دي_اف_بروسيسورس_بوكماركس_بوكماركس_بروسيسور": "accesspdf.processors.bookmarks.BookmarksProcessor",
    "اكسيس_بي_دي_اف_بروسيسورس_بوكماركس_بوكماركس_بروسيسور_بروسيس": "accesspdf.processors.bookmarks.BookmarksProcessor.process",
    "اكسيس_بي_دي_اف_بروسيسورس_تابليس_تابل_جريد": "accesspdf.processors.tables.TableGrid",
    "اكسيس_بي_دي_اف_بروسيسورس_تابليس_تابليس_بروسيسور": "accesspdf.processors.tables.TablesProcessor",
    "اكسيس_بي_دي_اف_بروسيسورس_تابليس_تابليس_بروسيسور_بروسيس": "accesspdf.processors.tables.TablesProcessor.process",
    "اكسيس_بي_دي_اف_بروسيسورس_تاجير_تاجير_بروسيسور": "accesspdf.processors.tagger.TaggerProcessor",
    "اكسيس_بي_دي_اف_بروسيسورس_تاجير_تاجير_بروسيسور_بروسيس": "accesspdf.processors.tagger.TaggerProcessor.process",
    "اكسيس_بي_دي_اف_بروسيسورس_ريدينج_وردير_ريدينج_وردير_بروسيسور": "accesspdf.processors.reading_order.ReadingOrderProcessor",
    "اكسيس_بي_دي_اف_بروسيسورس_ريدينج_وردير_ريدينج_وردير_بروسيسور_بروسيس": "accesspdf.processors.reading_order.ReadingOrderProcessor.process",
    "اكسيس_بي_دي_اف_بروسيسورس_لينكس_لينكس_بروسيسور": "accesspdf.processors.links.LinksProcessor",
    "اكسيس_بي_دي_اف_بروسيسورس_لينكس_لينكس_بروسيسور_بروسيس": "accesspdf.processors.links.LinksProcessor.process",
    "اكسيس_بي_دي_اف_بروسيسورس_ميتاداتا_ميتاداتا_بروسيسور": "accesspdf.processors.metadata.MetadataProcessor",
    "اكسيس_بي_دي_اف_بروسيسورس_ميتاداتا_ميتاداتا_بروسيسور_بروسيس": "accesspdf.processors.metadata.MetadataProcessor.process",
    "اكسيس_بي_دي_اف_بروسيسورس_هيدينجس_هيدينجس_بروسيسور": "accesspdf.processors.headings.HeadingsProcessor",
    "اكسيس_بي_دي_اف_بروسيسورس_هيدينجس_هيدينجس_بروسيسور_بروسيس": "accesspdf.processors.headings.HeadingsProcessor.process",
    "اكسيس_بي_دي_اف_بروفيديرس_أساس_الت_نص_جينيراتور": "accesspdf.providers.base.AltTextGenerator",
    "اكسيس_بي_دي_اف_بروفيديرس_أساس_الت_نص_جينيراتور_جينيرات": "accesspdf.providers.base.AltTextGenerator.generate",
    "اكسيس_بي_دي_اف_بروفيديرس_أساس_الت_نص_جينيراتور_هل_افيلابل": "accesspdf.providers.base.AltTextGenerator.is_available",
    "اكسيس_بي_دي_اف_بروفيديرس_أساس_الت_نص_نتيجة": "accesspdf.providers.base.AltTextResult",
    "اكسيس_بي_دي_اف_بروفيديرس_أساس_يماج_كونتيكست": "accesspdf.providers.base.ImageContext",
    "اكسيس_بي_دي_اف_بروفيديرس_انثروبيك_انثروبيك_بروفيدير": "accesspdf.providers.anthropic.AnthropicProvider",
    "اكسيس_بي_دي_اف_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_جينيرات": "accesspdf.providers.anthropic.AnthropicProvider.generate",
    "اكسيس_بي_دي_اف_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_هل_افيلابل": "accesspdf.providers.anthropic.AnthropicProvider.is_available",
    "اكسيس_بي_دي_اف_بروفيديرس_جلب_بروفيدير": "accesspdf.providers.get_provider",
    "اكسيس_بي_دي_اف_بروفيديرس_جيميني_جيميني_بروفيدير": "accesspdf.providers.gemini.GeminiProvider",
    "اكسيس_بي_دي_اف_بروفيديرس_جيميني_جيميني_بروفيدير_بريفليغت": "accesspdf.providers.gemini.GeminiProvider.preflight",
    "اكسيس_بي_دي_اف_بروفيديرس_جيميني_جيميني_بروفيدير_جينيرات": "accesspdf.providers.gemini.GeminiProvider.generate",
    "اكسيس_بي_دي_اف_بروفيديرس_جيميني_جيميني_بروفيدير_هل_افيلابل": "accesspdf.providers.gemini.GeminiProvider.is_available",
    "اكسيس_بي_دي_اف_بروفيديرس_قائمة_افيلابل": "accesspdf.providers.list_available",
    "اكسيس_بي_دي_اف_بروفيديرس_نوب_نو_وب_بروفيدير": "accesspdf.providers.noop.NoOpProvider",
    "اكسيس_بي_دي_اف_بروفيديرس_نوب_نو_وب_بروفيدير_جينيرات": "accesspdf.providers.noop.NoOpProvider.generate",
    "اكسيس_بي_دي_اف_بروفيديرس_نوب_نو_وب_بروفيدير_هل_افيلابل": "accesspdf.providers.noop.NoOpProvider.is_available",
    "اكسيس_بي_دي_اف_بروفيديرس_وبيني_افتح_AI_بروفيدير": "accesspdf.providers.openai.OpenAIProvider",
    "اكسيس_بي_دي_اف_بروفيديرس_وبيني_افتح_AI_بروفيدير_جينيرات": "accesspdf.providers.openai.OpenAIProvider.generate",
    "اكسيس_بي_دي_اف_بروفيديرس_وبيني_افتح_AI_بروفيدير_هل_افيلابل": "accesspdf.providers.openai.OpenAIProvider.is_available",
    "اكسيس_بي_دي_اف_بروفيديرس_ولاما_ولاما_بروفيدير": "accesspdf.providers.ollama.OllamaProvider",
    "اكسيس_بي_دي_اف_بروفيديرس_ولاما_ولاما_بروفيدير_بريفليغت": "accesspdf.providers.ollama.OllamaProvider.preflight",
    "اكسيس_بي_دي_اف_بروفيديرس_ولاما_ولاما_بروفيدير_جينيرات": "accesspdf.providers.ollama.OllamaProvider.generate",
    "اكسيس_بي_دي_اف_بروفيديرس_ولاما_ولاما_بروفيدير_هل_افيلابل": "accesspdf.providers.ollama.OllamaProvider.is_available",
    "اكسيس_بي_دي_اف_بيبيلين_ريجيستير_بروسيسور": "accesspdf.pipeline.register_processor",
    "اكسيس_بي_دي_اف_بيبيلين_شغّل_بيبيلين": "accesspdf.pipeline.run_pipeline",
    "اكسيس_بي_دي_اف_ريبورتير_اكتب_جسون_ريبورت": "accesspdf.reporter.write_json_report",
    "اكسيس_بي_دي_اف_ريبورتير_اكتب_ماركدون_ريبورت": "accesspdf.reporter.write_markdown_report",
    "اكسيس_بي_دي_اف_ريبورتير_فورمات_ريميدياتيون_سوماري": "accesspdf.reporter.format_remediation_summary",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب": "accesspdf.review.app.ReviewApp",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_ابروف": "accesspdf.review.app.ReviewApp.action_approve",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_التالي_يماج": "accesspdf.review.app.ReviewApp.action_next_image",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_بريف_يماج": "accesspdf.review.app.ReviewApp.action_prev_image",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_ساف": "accesspdf.review.app.ReviewApp.action_save",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_ساف_اند_يكسيت": "accesspdf.review.app.ReviewApp.action_save_and_exit",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_مارك_ديكوراتيف": "accesspdf.review.app.ReviewApp.action_mark_decorative",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_عند_بوتون_بريسيد": "accesspdf.review.app.ReviewApp.on_button_pressed",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_عند_ماونت": "accesspdf.review.app.ReviewApp.on_mount",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_كومبوس": "accesspdf.review.app.ReviewApp.compose",
    "اكسيس_بي_دي_اف_ريفيو_رينديرير_ريندير_يماج": "accesspdf.review.renderer.render_image",
    "اكسيس_بي_دي_اف_ريفيو_رينديرير_ريندير_يماج_بلين": "accesspdf.review.renderer.render_image_plain",
    "اكسيس_بي_دي_اف_ريفيو_رينديرير_يماج_ديمينسيونس_نص": "accesspdf.review.renderer.image_dimensions_text",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_الت_نص_يديتور": "accesspdf.review.widgets.AltTextEditor",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_الت_نص_يديتور_كومبوس": "accesspdf.review.widgets.AltTextEditor.compose",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور": "accesspdf.review.widgets.StatusSelector",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور_جلب_ستاتوس": "accesspdf.review.widgets.StatusSelector.get_status",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور_ضبط_ستاتوس": "accesspdf.review.widgets.StatusSelector.set_status",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور_كومبوس": "accesspdf.review.widgets.StatusSelector.compose",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_معلومات_بانيل": "accesspdf.review.widgets.InfoPanel",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_معلومات_بانيل_ريندير": "accesspdf.review.widgets.InfoPanel.render",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_نافيجاتيون_بار": "accesspdf.review.widgets.NavigationBar",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_نافيجاتيون_بار_كومبوس": "accesspdf.review.widgets.NavigationBar.compose",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_نافيجاتيون_بار_واتش_بروجريس": "accesspdf.review.widgets.NavigationBar.watch_progress",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_يماج_بريفيو": "accesspdf.review.widgets.ImagePreview",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_يماج_بريفيو_ريندير": "accesspdf.review.widgets.ImagePreview.render",
    "اكسيس_بي_دي_اف_كلي_باتش": "accesspdf.cli.batch",
    "اكسيس_بي_دي_اف_كلي_بروفيديرس": "accesspdf.cli.providers",
    "اكسيس_بي_دي_اف_كلي_تشيك": "accesspdf.cli.check",
    "اكسيس_بي_دي_اف_كلي_جينيرات_الت_نص": "accesspdf.cli.generate_alt_text",
    "اكسيس_بي_دي_اف_كلي_ريفيو": "accesspdf.cli.review",
    "اكسيس_بي_دي_اف_كلي_سيرف": "accesspdf.cli.serve",
    "اكسيس_بي_دي_اف_كلي_فيرسيون_رد_نداء": "accesspdf.cli.version_callback",
    "اكسيس_بي_دي_اف_كلي_فيكس": "accesspdf.cli.fix",
    "اكسيس_بي_دي_اف_كلي_مين": "accesspdf.cli.main",
    "اكسيس_بي_دي_اف_موديلس_اكسيسيبيليتي_يسوي": "accesspdf.models.AccessibilityIssue",
    "اكسيس_بي_دي_اف_موديلس_الت_نص_ستاتوس": "accesspdf.models.AltTextStatus",
    "اكسيس_بي_دي_اف_موديلس_اناليسيس_نتيجة": "accesspdf.models.AnalysisResult",
    "اكسيس_بي_دي_اف_موديلس_باتش_نتيجة": "accesspdf.models.BatchResult",
    "اكسيس_بي_دي_اف_موديلس_بروسيسور_نتيجة": "accesspdf.models.ProcessorResult",
    "اكسيس_بي_دي_اف_موديلس_تاج_معلومات": "accesspdf.models.TagInfo",
    "اكسيس_بي_دي_اف_موديلس_ريميدياتيون_نتيجة": "accesspdf.models.RemediationResult",
    "اكسيس_بي_دي_اف_موديلس_سيفيريتي": "accesspdf.models.Severity",
    "اكسيس_بي_دي_اف_موديلس_يماج_معلومات": "accesspdf.models.ImageInfo",
    "اكسيس_بي_دي_اف_وتيلس_كونتراست_بارس_بدف_كولور": "accesspdf.utils.contrast.parse_pdf_color",
    "اكسيس_بي_دي_اف_وتيلس_كونتراست_باسيس_ا": "accesspdf.utils.contrast.passes_aa",
    "اكسيس_بي_دي_اف_وتيلس_كونتراست_ريلاتيف_لومينانك": "accesspdf.utils.contrast.relative_luminance",
    "اكسيس_بي_دي_اف_وتيلس_كونتراست_كونتراست_راتيو": "accesspdf.utils.contrast.contrast_ratio",
    "اكسيس_بي_دي_اف_وريتير_فيناليز_اوتبوت": "accesspdf.writer.finalize_output",
    "اكسيس_بي_دي_اف_ويب_اب_إنشاء_اب": "accesspdf.web.app.create_app",
}

ACCESSPDF_CONSTS = {
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_CSS": "accesspdf.review.app.ReviewApp.CSS",
    "اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_TITLE": "accesspdf.review.app.ReviewApp.TITLE",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_الت_نص_يديتور_افتراضي_CSS": "accesspdf.review.widgets.AltTextEditor.DEFAULT_CSS",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور_افتراضي_CSS": "accesspdf.review.widgets.StatusSelector.DEFAULT_CSS",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_معلومات_بانيل_افتراضي_CSS": "accesspdf.review.widgets.InfoPanel.DEFAULT_CSS",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_نافيجاتيون_بار_افتراضي_CSS": "accesspdf.review.widgets.NavigationBar.DEFAULT_CSS",
    "اكسيس_بي_دي_اف_ريفيو_ويدجيتس_يماج_بريفيو_افتراضي_CSS": "accesspdf.review.widgets.ImagePreview.DEFAULT_CSS",
    "اكسيس_بي_دي_اف_موديلس_الت_نص_ستاتوس_NEEDS_ريفيو": "accesspdf.models.AltTextStatus.NEEDS_REVIEW",
    "اكسيس_بي_دي_اف_موديلس_الت_نص_ستاتوس_ابروفيد": "accesspdf.models.AltTextStatus.APPROVED",
    "اكسيس_بي_دي_اف_موديلس_الت_نص_ستاتوس_ديكوراتيف": "accesspdf.models.AltTextStatus.DECORATIVE",
    "اكسيس_بي_دي_اف_موديلس_سيفيريتي_ERROR": "accesspdf.models.Severity.ERROR",
    "اكسيس_بي_دي_اف_موديلس_سيفيريتي_INFO": "accesspdf.models.Severity.INFO",
    "اكسيس_بي_دي_اف_موديلس_سيفيريتي_وارنينج": "accesspdf.models.Severity.WARNING",
    "اكسيس_بي_دي_اف_ويب_اب_STAGE_DONE": "accesspdf.web.app.STAGE_DONE",
    "اكسيس_بي_دي_اف_ويب_اب_STAGE_ERROR": "accesspdf.web.app.STAGE_ERROR",
    "اكسيس_بي_دي_اف_ويب_اب_STAGE_اناليزينج": "accesspdf.web.app.STAGE_ANALYZING",
    "اكسيس_بي_دي_اف_ويب_اب_STAGE_فيكسينج": "accesspdf.web.app.STAGE_FIXING",
    "اكسيس_بي_دي_اف_ويب_اب_STAGE_لودينج": "accesspdf.web.app.STAGE_LOADING",
    "اكسيس_بي_دي_اف_ويب_اب_STAGE_وبلودينج": "accesspdf.web.app.STAGE_UPLOADING",
}

IMPORT_MODULES = ['accesspdf', 'accesspdf.alttext.extract', 'accesspdf.alttext.injector', 'accesspdf.alttext.sidecar', 'accesspdf.analyzer', 'accesspdf.cli', 'accesspdf.config', 'accesspdf.models', 'accesspdf.pipeline', 'accesspdf.processors.base', 'accesspdf.processors.bookmarks', 'accesspdf.processors.headings', 'accesspdf.processors.links', 'accesspdf.processors.metadata', 'accesspdf.processors.reading_order', 'accesspdf.processors.tables', 'accesspdf.processors.tagger', 'accesspdf.providers', 'accesspdf.providers.anthropic', 'accesspdf.providers.base', 'accesspdf.providers.gemini', 'accesspdf.providers.noop', 'accesspdf.providers.ollama', 'accesspdf.providers.openai', 'accesspdf.reporter', 'accesspdf.review.app', 'accesspdf.review.renderer', 'accesspdf.review.widgets', 'accesspdf.utils.contrast', 'accesspdf.web.app', 'accesspdf.writer']
IMPORT_CHECK = r"(?<![\w.])(?:accesspdf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACCESSPDF_HELP = [
    "# accesspdf - مكتبة accesspdf للغة APL",
]

_ACCESSPDF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _accesspdf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACCESSPDF_CONSTS:
        return ACCESSPDF_CONSTS[word]
    if word in ACCESSPDF_FUNCS:
        return ACCESSPDF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACCESSPDF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACCESSPDF_TOKEN.sub(_accesspdf_replace, text)
