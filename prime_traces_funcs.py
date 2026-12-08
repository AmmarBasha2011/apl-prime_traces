"""مولّد تلقائياً — مكتبة prime_traces لـ APL.

مكتبة prime_traces للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prime_traces، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRIME_TRACES_FUNCS = {
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت": "prime_traces.async_traces.AsyncTracesClient",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_احذف": "prime_traces.async_traces.AsyncTracesClient.delete",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_احذف_شغّل": "prime_traces.async_traces.AsyncTracesClient.delete_run",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_اكلوس": "prime_traces.async_traces.AsyncTracesClient.aclose",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_تكرار": "prime_traces.async_traces.AsyncTracesClient.iter",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_جلب": "prime_traces.async_traces.AsyncTracesClient.get",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_جلب_راو": "prime_traces.async_traces.AsyncTracesClient.get_raw",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_جلب_شغّل": "prime_traces.async_traces.AsyncTracesClient.get_run",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_جلب_يبيسود": "prime_traces.async_traces.AsyncTracesClient.get_episode",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_جلب_يبيسود_راو": "prime_traces.async_traces.AsyncTracesClient.get_episode_raw",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_دونلود_راو": "prime_traces.async_traces.AsyncTracesClient.download_raw",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_سيرتش": "prime_traces.async_traces.AsyncTracesClient.search",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_قائمة": "prime_traces.async_traces.AsyncTracesClient.list",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_قائمة_رونس": "prime_traces.async_traces.AsyncTracesClient.list_runs",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_قائمة_شغّل_ستيبس": "prime_traces.async_traces.AsyncTracesClient.list_run_steps",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_قائمة_كالس": "prime_traces.async_traces.AsyncTracesClient.list_calls",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_قائمة_نوديس": "prime_traces.async_traces.AsyncTracesClient.list_nodes",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_قائمة_يبيسود_تراسيس": "prime_traces.async_traces.AsyncTracesClient.list_episode_traces",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_قائمة_يبيسوديس": "prime_traces.async_traces.AsyncTracesClient.list_episodes",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_وبلود_أسطر": "prime_traces.async_traces.AsyncTracesClient.upload_lines",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_وبلود_ريكوردس": "prime_traces.async_traces.AsyncTracesClient.upload_records",
    "بريم_تراسيس_اسينك_تراسيس_اسينك_تراسيس_كلينت_وبلود_ملف": "prime_traces.async_traces.AsyncTracesClient.upload_file",
    "بريم_تراسيس_باتشينج_اقرأ_جسونل_أسطر": "prime_traces.batching.read_jsonl_lines",
    "بريم_تراسيس_باتشينج_باتش": "prime_traces.batching.Batch",
    "بريم_تراسيس_باتشينج_تكرار_باتشيس": "prime_traces.batching.iter_batches",
    "بريم_تراسيس_باتشينج_يتير_باتشيس": "prime_traces.batching.aiter_batches",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت": "prime_traces.traces.TracesClient",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_أغلق": "prime_traces.traces.TracesClient.close",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_احذف": "prime_traces.traces.TracesClient.delete",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_احذف_شغّل": "prime_traces.traces.TracesClient.delete_run",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_تكرار": "prime_traces.traces.TracesClient.iter",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_جلب": "prime_traces.traces.TracesClient.get",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_جلب_راو": "prime_traces.traces.TracesClient.get_raw",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_جلب_شغّل": "prime_traces.traces.TracesClient.get_run",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_جلب_يبيسود": "prime_traces.traces.TracesClient.get_episode",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_جلب_يبيسود_راو": "prime_traces.traces.TracesClient.get_episode_raw",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_دونلود_راو": "prime_traces.traces.TracesClient.download_raw",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_سيرتش": "prime_traces.traces.TracesClient.search",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_قائمة": "prime_traces.traces.TracesClient.list",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_قائمة_رونس": "prime_traces.traces.TracesClient.list_runs",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_قائمة_شغّل_ستيبس": "prime_traces.traces.TracesClient.list_run_steps",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_قائمة_كالس": "prime_traces.traces.TracesClient.list_calls",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_قائمة_نوديس": "prime_traces.traces.TracesClient.list_nodes",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_قائمة_يبيسود_تراسيس": "prime_traces.traces.TracesClient.list_episode_traces",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_قائمة_يبيسوديس": "prime_traces.traces.TracesClient.list_episodes",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_وبلود_أسطر": "prime_traces.traces.TracesClient.upload_lines",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_وبلود_ريكوردس": "prime_traces.traces.TracesClient.upload_records",
    "بريم_تراسيس_تراسيس_تراسيس_كلينت_وبلود_ملف": "prime_traces.traces.TracesClient.upload_file",
    "بريم_تراسيس_تراسيس_سوبورتس_إلى_ريكورد": "prime_traces.traces.SupportsToRecord",
    "بريم_تراسيس_تراسيس_سوبورتس_إلى_ريكورد_إلى_ريكورد": "prime_traces.traces.SupportsToRecord.to_record",
    "بريم_تراسيس_كور_إعداد_إعداد": "prime_traces.core.config.Config",
    "بريم_تراسيس_كور_اسينك_كلينت_إعادة_محاولة_نوم": "prime_traces.core.async_client.retry_sleep",
    "بريم_تراسيس_كور_اسينك_كلينت_اسينك_تراسيس_API_كلينت": "prime_traces.core.async_client.AsyncTracesAPIClient",
    "بريم_تراسيس_كور_اسينك_كلينت_اسينك_تراسيس_API_كلينت_احذف": "prime_traces.core.async_client.AsyncTracesAPIClient.delete",
    "بريم_تراسيس_كور_اسينك_كلينت_اسينك_تراسيس_API_كلينت_اكلوس": "prime_traces.core.async_client.AsyncTracesAPIClient.aclose",
    "بريم_تراسيس_كور_اسينك_كلينت_اسينك_تراسيس_API_كلينت_تدفق_بايتات": "prime_traces.core.async_client.AsyncTracesAPIClient.stream_bytes",
    "بريم_تراسيس_كور_اسينك_كلينت_اسينك_تراسيس_API_كلينت_جلب_جسون": "prime_traces.core.async_client.AsyncTracesAPIClient.get_json",
    "بريم_تراسيس_كور_اسينك_كلينت_اسينك_تراسيس_API_كلينت_وبلود_باتش": "prime_traces.core.async_client.AsyncTracesAPIClient.upload_batch",
    "بريم_تراسيس_كور_كلينت_أساس_تراسيس_API_كلينت": "prime_traces.core.client.BaseTracesAPIClient",
    "بريم_تراسيس_كور_كلينت_إعادة_محاولة_تأخير": "prime_traces.core.client.retry_delay",
    "بريم_تراسيس_كور_كلينت_تراسيس_API_كلينت": "prime_traces.core.client.TracesAPIClient",
    "بريم_تراسيس_كور_كلينت_تراسيس_API_كلينت_أغلق": "prime_traces.core.client.TracesAPIClient.close",
    "بريم_تراسيس_كور_كلينت_تراسيس_API_كلينت_احذف": "prime_traces.core.client.TracesAPIClient.delete",
    "بريم_تراسيس_كور_كلينت_تراسيس_API_كلينت_تدفق_بايتات": "prime_traces.core.client.TracesAPIClient.stream_bytes",
    "بريم_تراسيس_كور_كلينت_تراسيس_API_كلينت_جلب_جسون": "prime_traces.core.client.TracesAPIClient.get_json",
    "بريم_تراسيس_كور_كلينت_تراسيس_API_كلينت_وبلود_باتش": "prime_traces.core.client.TracesAPIClient.upload_batch",
    "بريم_تراسيس_كور_كلينت_ريس_فور_ريسبونس": "prime_traces.core.client.raise_for_response",
    "بريم_تراسيس_كور_كلينت_هل_امبيجواوس_احذف_فيلور": "prime_traces.core.client.is_ambiguous_delete_failure",
    "بريم_تراسيس_موديلس_تراك_استدعاء": "prime_traces.models.TraceCall",
    "بريم_تراسيس_موديلس_تراك_استدعاء_باج": "prime_traces.models.TraceCallPage",
    "بريم_تراسيس_موديلس_تراك_سوماري": "prime_traces.models.TraceSummary",
    "بريم_تراسيس_موديلس_تراك_سيرتش_باج": "prime_traces.models.TraceSearchPage",
    "بريم_تراسيس_موديلس_تراك_سيرتش_طابق": "prime_traces.models.TraceSearchMatch",
    "بريم_تراسيس_موديلس_تراك_سيرتش_كوفيراج": "prime_traces.models.TraceSearchCoverage",
    "بريم_تراسيس_موديلس_تراك_قائمة_باج": "prime_traces.models.TraceListPage",
    "بريم_تراسيس_موديلس_تراك_نود": "prime_traces.models.TraceNode",
    "بريم_تراسيس_موديلس_تراك_نود_باج": "prime_traces.models.TraceNodePage",
    "بريم_تراسيس_موديلس_خطأ_كود": "prime_traces.models.ErrorCode",
    "بريم_تراسيس_موديلس_سطر_فورمات": "prime_traces.models.LineFormat",
    "بريم_تراسيس_موديلس_سكور": "prime_traces.models.Score",
    "بريم_تراسيس_موديلس_شغّل_ستيب": "prime_traces.models.RunStep",
    "بريم_تراسيس_موديلس_شغّل_ستيب_قائمة": "prime_traces.models.RunStepList",
    "بريم_تراسيس_موديلس_شغّل_سوماري": "prime_traces.models.RunSummary",
    "بريم_تراسيس_موديلس_شغّل_قائمة_باج": "prime_traces.models.RunListPage",
    "بريم_تراسيس_موديلس_موديل_معلومات": "prime_traces.models.ModelInfo",
    "بريم_تراسيس_موديلس_نود_ميساج": "prime_traces.models.NodeMessage",
    "بريم_تراسيس_موديلس_وبلود_ريسيبت": "prime_traces.models.UploadReceipt",
    "بريم_تراسيس_موديلس_يبيسود_تراك_اجريجات": "prime_traces.models.EpisodeTraceAggregate",
    "بريم_تراسيس_موديلس_يبيسود_خطأ": "prime_traces.models.EpisodeError",
    "بريم_تراسيس_موديلس_يبيسود_ديتيل": "prime_traces.models.EpisodeDetail",
    "بريم_تراسيس_موديلس_يبيسود_سوماري": "prime_traces.models.EpisodeSummary",
    "بريم_تراسيس_موديلس_يبيسود_قائمة_باج": "prime_traces.models.EpisodeListPage",
    "بريم_تراسيس_موديلس_يكسيكوتيون": "prime_traces.models.Execution",
    "بريم_تراسيس_يكسيبتيونس_API_خطأ": "prime_traces.exceptions.APIError",
    "بريم_تراسيس_يكسيبتيونس_API_مهلة_خطأ": "prime_traces.exceptions.APITimeoutError",
    "بريم_تراسيس_يكسيبتيونس_امبيجواوس_احذف_خطأ": "prime_traces.exceptions.AmbiguousDeleteError",
    "بريم_تراسيس_يكسيبتيونس_بريم_تراسيس_خطأ": "prime_traces.exceptions.PrimeTracesError",
    "بريم_تراسيس_يكسيبتيونس_بيمينت_ريكويريد_خطأ": "prime_traces.exceptions.PaymentRequiredError",
    "بريم_تراسيس_يكسيبتيونس_تراك_تو_لارج_خطأ": "prime_traces.exceptions.TraceTooLargeError",
    "بريم_تراسيس_يكسيبتيونس_تراك_نوت_ينديكسيد_خطأ": "prime_traces.exceptions.TraceNotIndexedError",
    "بريم_تراسيس_يكسيبتيونس_ترانسبورت_خطأ": "prime_traces.exceptions.TransportError",
    "بريم_تراسيس_يكسيبتيونس_ريتريابل_API_خطأ": "prime_traces.exceptions.RetryableAPIError",
    "بريم_تراسيس_يكسيبتيونس_سطر_فورمات_كونفليكت_خطأ": "prime_traces.exceptions.LineFormatConflictError",
    "بريم_تراسيس_يكسيبتيونس_فاليداتيون_ريجيكتيد_خطأ": "prime_traces.exceptions.ValidationRejectedError",
    "بريم_تراسيس_يكسيبتيونس_فوربيدين_خطأ": "prime_traces.exceptions.ForbiddenError",
    "بريم_تراسيس_يكسيبتيونس_نوت_فاوند_خطأ": "prime_traces.exceptions.NotFoundError",
    "بريم_تراسيس_يكسيبتيونس_وناوثوريزيد_خطأ": "prime_traces.exceptions.UnauthorizedError",
}

PRIME_TRACES_CONSTS = {
    "بريم_تراسيس_MAX_BATCH_BYTES": "prime_traces.MAX_BATCH_BYTES",
    "بريم_تراسيس_MAX_BATCH_LINES": "prime_traces.MAX_BATCH_LINES",
    "بريم_تراسيس_MAX_LINE_BYTES": "prime_traces.MAX_LINE_BYTES",
    "بريم_تراسيس_اسينك_تراسيس_افتراضي_MAX_محاولات": "prime_traces.async_traces.DEFAULT_MAX_ATTEMPTS",
    "بريم_تراسيس_اسينك_تراسيس_افتراضي_تارجيت_BATCH_BYTES": "prime_traces.async_traces.DEFAULT_TARGET_BATCH_BYTES",
    "بريم_تراسيس_افتراضي_تارجيت_BATCH_BYTES": "prime_traces.DEFAULT_TARGET_BATCH_BYTES",
    "بريم_تراسيس_باتشينج_MAX_BATCH_BYTES": "prime_traces.batching.MAX_BATCH_BYTES",
    "بريم_تراسيس_باتشينج_MAX_BATCH_LINES": "prime_traces.batching.MAX_BATCH_LINES",
    "بريم_تراسيس_باتشينج_MAX_LINE_BYTES": "prime_traces.batching.MAX_LINE_BYTES",
    "بريم_تراسيس_باتشينج_MIB": "prime_traces.batching.MIB",
    "بريم_تراسيس_باتشينج_افتراضي_تارجيت_BATCH_BYTES": "prime_traces.batching.DEFAULT_TARGET_BATCH_BYTES",
    "بريم_تراسيس_تراسيس_FIRST_كومبليتيد": "prime_traces.traces.FIRST_COMPLETED",
    "بريم_تراسيس_تراسيس_افتراضي_MAX_IN_فليغت": "prime_traces.traces.DEFAULT_MAX_IN_FLIGHT",
    "بريم_تراسيس_تراسيس_افتراضي_MAX_محاولات": "prime_traces.traces.DEFAULT_MAX_ATTEMPTS",
    "بريم_تراسيس_تراسيس_افتراضي_تارجيت_BATCH_BYTES": "prime_traces.traces.DEFAULT_TARGET_BATCH_BYTES",
    "بريم_تراسيس_تراسيس_ريكورد_خيارات": "prime_traces.traces.RECORD_OPTIONS",
    "بريم_تراسيس_كور_إعداد_إعداد_افتراضي_BASE_URL": "prime_traces.core.config.Config.DEFAULT_BASE_URL",
    "بريم_تراسيس_كور_إعداد_إعداد_افتراضي_تراسيس_URL": "prime_traces.core.config.Config.DEFAULT_TRACES_URL",
    "بريم_تراسيس_كور_اسينك_كلينت_GZIP_LEVEL": "prime_traces.core.async_client.GZIP_LEVEL",
    "بريم_تراسيس_كور_اسينك_كلينت_يديمبوتينت_RETRY_محاولات": "prime_traces.core.async_client.IDEMPOTENT_RETRY_ATTEMPTS",
    "بريم_تراسيس_كور_كلينت_GZIP_LEVEL": "prime_traces.core.client.GZIP_LEVEL",
    "بريم_تراسيس_كور_كلينت_يديمبوتينت_RETRY_محاولات": "prime_traces.core.client.IDEMPOTENT_RETRY_ATTEMPTS",
    "بريم_تراسيس_موديلس_خطأ_كود_AUTH_ونافيلابل": "prime_traces.models.ErrorCode.AUTH_UNAVAILABLE",
    "بريم_تراسيس_موديلس_خطأ_كود_LINE_فورمات_كونفليكت": "prime_traces.models.ErrorCode.LINE_FORMAT_CONFLICT",
    "بريم_تراسيس_موديلس_خطأ_كود_LINE_فورمات_ميسماتش": "prime_traces.models.ErrorCode.LINE_FORMAT_MISMATCH",
    "بريم_تراسيس_موديلس_خطأ_كود_RATE_ليميتيد": "prime_traces.models.ErrorCode.RATE_LIMITED",
    "بريم_تراسيس_موديلس_خطأ_كود_RUN_NOT_FOUND": "prime_traces.models.ErrorCode.RUN_NOT_FOUND",
    "بريم_تراسيس_موديلس_خطأ_كود_TOO_MANY_تراسيس_IN_وبلود": "prime_traces.models.ErrorCode.TOO_MANY_TRACES_IN_UPLOAD",
    "بريم_تراسيس_موديلس_خطأ_كود_TOO_MANY_تراسيس_IN_يبيسود": "prime_traces.models.ErrorCode.TOO_MANY_TRACES_IN_EPISODE",
    "بريم_تراسيس_موديلس_خطأ_كود_TRACE_NOT_FOUND": "prime_traces.models.ErrorCode.TRACE_NOT_FOUND",
    "بريم_تراسيس_موديلس_خطأ_كود_TRACE_NOT_ينديكسيد": "prime_traces.models.ErrorCode.TRACE_NOT_INDEXED",
    "بريم_تراسيس_موديلس_خطأ_كود_TRACE_TOO_LARGE": "prime_traces.models.ErrorCode.TRACE_TOO_LARGE",
    "بريم_تراسيس_موديلس_خطأ_كود_دوبليكات_TRACE_ID": "prime_traces.models.ErrorCode.DUPLICATE_TRACE_ID",
    "بريم_تراسيس_موديلس_خطأ_كود_دوبليكات_يبيسود_ID": "prime_traces.models.ErrorCode.DUPLICATE_EPISODE_ID",
    "بريم_تراسيس_موديلس_خطأ_كود_ديجيست_ميسماتش": "prime_traces.models.ErrorCode.DIGEST_MISMATCH",
    "بريم_تراسيس_موديلس_خطأ_كود_ستوراج_ونافيلابل": "prime_traces.models.ErrorCode.STORAGE_UNAVAILABLE",
    "بريم_تراسيس_موديلس_خطأ_كود_سيرفيك_NOT_ينابليد": "prime_traces.models.ErrorCode.SERVICE_NOT_ENABLED",
    "بريم_تراسيس_موديلس_خطأ_كود_فوربيدين": "prime_traces.models.ErrorCode.FORBIDDEN",
    "بريم_تراسيس_موديلس_خطأ_كود_كريتيد_AT_OUT_OF_نافذة": "prime_traces.models.ErrorCode.CREATED_AT_OUT_OF_WINDOW",
    "بريم_تراسيس_موديلس_خطأ_كود_مالفورميد_ينكودينج": "prime_traces.models.ErrorCode.MALFORMED_ENCODING",
    "بريم_تراسيس_موديلس_خطأ_كود_وبلود_TOO_LARGE": "prime_traces.models.ErrorCode.UPLOAD_TOO_LARGE",
    "بريم_تراسيس_موديلس_خطأ_كود_وريتير_POOL_ساتوراتيد": "prime_traces.models.ErrorCode.WRITER_POOL_SATURATED",
    "بريم_تراسيس_موديلس_خطأ_كود_وناوثينتيكاتيد": "prime_traces.models.ErrorCode.UNAUTHENTICATED",
    "بريم_تراسيس_موديلس_خطأ_كود_ونسوبورتيد_ستشيما_فيرسيون": "prime_traces.models.ErrorCode.UNSUPPORTED_SCHEMA_VERSION",
    "بريم_تراسيس_موديلس_خطأ_كود_ونكنون_يبيسود_ريفيرينك": "prime_traces.models.ErrorCode.UNKNOWN_EPISODE_REFERENCE",
    "بريم_تراسيس_موديلس_خطأ_كود_يبيسود_ID_TOO_LONG": "prime_traces.models.ErrorCode.EPISODE_ID_TOO_LONG",
    "بريم_تراسيس_موديلس_خطأ_كود_يبيسود_NOT_FOUND": "prime_traces.models.ErrorCode.EPISODE_NOT_FOUND",
    "بريم_تراسيس_موديلس_خطأ_كود_يكسبورت_JOB_NOT_FOUND": "prime_traces.models.ErrorCode.EXPORT_JOB_NOT_FOUND",
    "بريم_تراسيس_موديلس_خطأ_كود_ينجيست_كاباسيتي_يكسيديد": "prime_traces.models.ErrorCode.INGEST_CAPACITY_EXCEEDED",
    "بريم_تراسيس_موديلس_خطأ_كود_ينجيست_ونافيلابل": "prime_traces.models.ErrorCode.INGEST_UNAVAILABLE",
    "بريم_تراسيس_موديلس_خطأ_كود_ينفاليد_TRACE": "prime_traces.models.ErrorCode.INVALID_TRACE",
    "بريم_تراسيس_موديلس_خطأ_كود_ينفاليد_صفّي": "prime_traces.models.ErrorCode.INVALID_FILTER",
    "بريم_تراسيس_موديلس_خطأ_كود_ينفاليد_كورسور": "prime_traces.models.ErrorCode.INVALID_CURSOR",
    "بريم_تراسيس_موديلس_خطأ_كود_ينفاليد_ميتاداتا": "prime_traces.models.ErrorCode.INVALID_METADATA",
    "بريم_تراسيس_موديلس_خطأ_كود_ينفاليد_يديمبوتينسي_KEY": "prime_traces.models.ErrorCode.INVALID_IDEMPOTENCY_KEY",
    "بريم_تراسيس_موديلس_خطأ_كود_ينفيرونمينت_ID_TOO_LONG": "prime_traces.models.ErrorCode.ENVIRONMENT_ID_TOO_LONG",
    "بريم_تراسيس_موديلس_سطر_فورمات_TRACE": "prime_traces.models.LineFormat.TRACE",
    "بريم_تراسيس_موديلس_سطر_فورمات_يبيسود": "prime_traces.models.LineFormat.EPISODE",
}

IMPORT_MODULES = ['prime_traces', 'prime_traces.async_traces', 'prime_traces.batching', 'prime_traces.core.async_client', 'prime_traces.core.client', 'prime_traces.core.config', 'prime_traces.exceptions', 'prime_traces.models', 'prime_traces.traces']
IMPORT_CHECK = r"(?<![\w.])(?:prime_traces)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRIME_TRACES_HELP = [
    "# prime_traces - مكتبة prime_traces للغة APL",
]

_PRIME_TRACES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prime_traces_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRIME_TRACES_CONSTS:
        return PRIME_TRACES_CONSTS[word]
    if word in PRIME_TRACES_FUNCS:
        return PRIME_TRACES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRIME_TRACES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRIME_TRACES_TOKEN.sub(_prime_traces_replace, text)
