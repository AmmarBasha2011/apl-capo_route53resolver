"""مولّد تلقائياً — مكتبة capo_route53resolver لـ APL.

مكتبة capo_route53resolver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية capo_route53resolver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAPO_ROUTE53RESOLVER_FUNCS = {
    "كابو_راوت_53_ريسولفير_يرورس_اكسيس_دينيد_استثناء_اكسيس_دينيد_استثناء": "capo_route53resolver.errors.access_denied_exception.AccessDeniedException",
    "كابو_راوت_53_ريسولفير_يرورس_اكسيس_دينيد_استثناء_اكسيس_دينيد_استثناء_2": "capo_route53resolver.errors.access_denied_exception.AccessDeniedException_",
    "كابو_راوت_53_ريسولفير_يرورس_اكسيس_دينيد_استثناء_اكسيس_دينيد_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.access_denied_exception.AccessDeniedException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_اكسيس_دينيد_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.access_denied_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_اكسيس_دينيد_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.access_denied_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ثروتلينج_استثناء_ثروتلينج_استثناء": "capo_route53resolver.errors.throttling_exception.ThrottlingException",
    "كابو_راوت_53_ريسولفير_يرورس_ثروتلينج_استثناء_ثروتلينج_استثناء_2": "capo_route53resolver.errors.throttling_exception.ThrottlingException_",
    "كابو_راوت_53_ريسولفير_يرورس_ثروتلينج_استثناء_ثروتلينج_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.throttling_exception.ThrottlingException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ثروتلينج_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.throttling_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ثروتلينج_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.throttling_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_حد_يكسيديد_استثناء_حد_يكسيديد_استثناء": "capo_route53resolver.errors.limit_exceeded_exception.LimitExceededException",
    "كابو_راوت_53_ريسولفير_يرورس_حد_يكسيديد_استثناء_حد_يكسيديد_استثناء_2": "capo_route53resolver.errors.limit_exceeded_exception.LimitExceededException_",
    "كابو_راوت_53_ريسولفير_يرورس_حد_يكسيديد_استثناء_حد_يكسيديد_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.limit_exceeded_exception.LimitExceededException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_حد_يكسيديد_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.limit_exceeded_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_حد_يكسيديد_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.limit_exceeded_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_نوت_فاوند_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.resource_not_found_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_نوت_فاوند_استثناء_ريساورك_نوت_فاوند_استثناء": "capo_route53resolver.errors.resource_not_found_exception.ResourceNotFoundException",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_نوت_فاوند_استثناء_ريساورك_نوت_فاوند_استثناء_2": "capo_route53resolver.errors.resource_not_found_exception.ResourceNotFoundException_",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_نوت_فاوند_استثناء_ريساورك_نوت_فاوند_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.resource_not_found_exception.ResourceNotFoundException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_نوت_فاوند_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.resource_not_found_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ونافيلابل_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.resource_unavailable_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ونافيلابل_استثناء_ريساورك_ونافيلابل_استثناء": "capo_route53resolver.errors.resource_unavailable_exception.ResourceUnavailableException",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ونافيلابل_استثناء_ريساورك_ونافيلابل_استثناء_2": "capo_route53resolver.errors.resource_unavailable_exception.ResourceUnavailableException_",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ونافيلابل_استثناء_ريساورك_ونافيلابل_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.resource_unavailable_exception.ResourceUnavailableException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ونافيلابل_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.resource_unavailable_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_يكسيستس_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.resource_exists_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_يكسيستس_استثناء_ريساورك_يكسيستس_استثناء": "capo_route53resolver.errors.resource_exists_exception.ResourceExistsException",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_يكسيستس_استثناء_ريساورك_يكسيستس_استثناء_2": "capo_route53resolver.errors.resource_exists_exception.ResourceExistsException_",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_يكسيستس_استثناء_ريساورك_يكسيستس_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.resource_exists_exception.ResourceExistsException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_يكسيستس_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.resource_exists_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ين_وس_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.resource_in_use_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ين_وس_استثناء_ريساورك_ين_وس_استثناء": "capo_route53resolver.errors.resource_in_use_exception.ResourceInUseException",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ين_وس_استثناء_ريساورك_ين_وس_استثناء_2": "capo_route53resolver.errors.resource_in_use_exception.ResourceInUseException_",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ين_وس_استثناء_ريساورك_ين_وس_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.resource_in_use_exception.ResourceInUseException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ين_وس_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.resource_in_use_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_سيرفيك_كوتا_يكسيديد_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.service_quota_exceeded_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_سيرفيك_كوتا_يكسيديد_استثناء_سيرفيك_كوتا_يكسيديد_استثناء": "capo_route53resolver.errors.service_quota_exceeded_exception.ServiceQuotaExceededException",
    "كابو_راوت_53_ريسولفير_يرورس_سيرفيك_كوتا_يكسيديد_استثناء_سيرفيك_كوتا_يكسيديد_استثناء_2": "capo_route53resolver.errors.service_quota_exceeded_exception.ServiceQuotaExceededException_",
    "كابو_راوت_53_ريسولفير_يرورس_سيرفيك_كوتا_يكسيديد_استثناء_سيرفيك_كوتا_يكسيديد_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.service_quota_exceeded_exception.ServiceQuotaExceededException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_سيرفيك_كوتا_يكسيديد_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.service_quota_exceeded_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_فاليداتيون_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.validation_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_فاليداتيون_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.validation_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_فاليداتيون_استثناء_فاليداتيون_استثناء": "capo_route53resolver.errors.validation_exception.ValidationException",
    "كابو_راوت_53_ريسولفير_يرورس_فاليداتيون_استثناء_فاليداتيون_استثناء_2": "capo_route53resolver.errors.validation_exception.ValidationException_",
    "كابو_راوت_53_ريسولفير_يرورس_فاليداتيون_استثناء_فاليداتيون_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.validation_exception.ValidationException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_كونفليكت_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.conflict_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_كونفليكت_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.conflict_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_كونفليكت_استثناء_كونفليكت_استثناء": "capo_route53resolver.errors.conflict_exception.ConflictException",
    "كابو_راوت_53_ريسولفير_يرورس_كونفليكت_استثناء_كونفليكت_استثناء_2": "capo_route53resolver.errors.conflict_exception.ConflictException_",
    "كابو_راوت_53_ريسولفير_يرورس_كونفليكت_استثناء_كونفليكت_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.conflict_exception.ConflictException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ونكنون_ريساورك_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.unknown_resource_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ونكنون_ريساورك_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.unknown_resource_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ونكنون_ريساورك_استثناء_ونكنون_ريساورك_استثناء": "capo_route53resolver.errors.unknown_resource_exception.UnknownResourceException",
    "كابو_راوت_53_ريسولفير_يرورس_ونكنون_ريساورك_استثناء_ونكنون_ريساورك_استثناء_2": "capo_route53resolver.errors.unknown_resource_exception.UnknownResourceException_",
    "كابو_راوت_53_ريسولفير_يرورس_ونكنون_ريساورك_استثناء_ونكنون_ريساورك_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.unknown_resource_exception.UnknownResourceException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينتيرنال_سيرفيك_خطأ_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.internal_service_error_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينتيرنال_سيرفيك_خطأ_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.internal_service_error_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينتيرنال_سيرفيك_خطأ_استثناء_ينتيرنال_سيرفيك_خطأ_استثناء": "capo_route53resolver.errors.internal_service_error_exception.InternalServiceErrorException",
    "كابو_راوت_53_ريسولفير_يرورس_ينتيرنال_سيرفيك_خطأ_استثناء_ينتيرنال_سيرفيك_خطأ_استثناء_2": "capo_route53resolver.errors.internal_service_error_exception.InternalServiceErrorException_",
    "كابو_راوت_53_ريسولفير_يرورس_ينتيرنال_سيرفيك_خطأ_استثناء_ينتيرنال_سيرفيك_خطأ_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.internal_service_error_exception.InternalServiceErrorException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_التالي_توكين_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_next_token_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_التالي_توكين_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_next_token_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_التالي_توكين_استثناء_ينفاليد_التالي_توكين_استثناء": "capo_route53resolver.errors.invalid_next_token_exception.InvalidNextTokenException",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_التالي_توكين_استثناء_ينفاليد_التالي_توكين_استثناء_2": "capo_route53resolver.errors.invalid_next_token_exception.InvalidNextTokenException_",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_التالي_توكين_استثناء_ينفاليد_التالي_توكين_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_next_token_exception.InvalidNextTokenException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_باراميتير_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_parameter_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_باراميتير_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_parameter_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_باراميتير_استثناء_ينفاليد_باراميتير_استثناء": "capo_route53resolver.errors.invalid_parameter_exception.InvalidParameterException",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_باراميتير_استثناء_ينفاليد_باراميتير_استثناء_2": "capo_route53resolver.errors.invalid_parameter_exception.InvalidParameterException_",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_باراميتير_استثناء_ينفاليد_باراميتير_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_parameter_exception.InvalidParameterException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_بوليسي_دوكومينت_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_policy_document.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_بوليسي_دوكومينت_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_policy_document.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_بوليسي_دوكومينت_ينفاليد_بوليسي_دوكومينت": "capo_route53resolver.errors.invalid_policy_document.InvalidPolicyDocument",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_بوليسي_دوكومينت_ينفاليد_بوليسي_دوكومينت_2": "capo_route53resolver.errors.invalid_policy_document.InvalidPolicyDocument_",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_بوليسي_دوكومينت_ينفاليد_بوليسي_دوكومينت_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_policy_document.InvalidPolicyDocument.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_تاج_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_tag_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_تاج_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_tag_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_تاج_استثناء_ينفاليد_تاج_استثناء": "capo_route53resolver.errors.invalid_tag_exception.InvalidTagException",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_تاج_استثناء_ينفاليد_تاج_استثناء_2": "capo_route53resolver.errors.invalid_tag_exception.InvalidTagException_",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_تاج_استثناء_ينفاليد_تاج_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_tag_exception.InvalidTagException.from_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_ريكويست_استثناء_ديسيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_request_exception.deserialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_ريكويست_استثناء_سيرياليز_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_request_exception.serialize_aws_json_1_1",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_ريكويست_استثناء_ينفاليد_ريكويست_استثناء": "capo_route53resolver.errors.invalid_request_exception.InvalidRequestException",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_ريكويست_استثناء_ينفاليد_ريكويست_استثناء_2": "capo_route53resolver.errors.invalid_request_exception.InvalidRequestException_",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_ريكويست_استثناء_ينفاليد_ريكويست_استثناء_فروم_اوس_جسون_1_1": "capo_route53resolver.errors.invalid_request_exception.InvalidRequestException.from_aws_json_1_1",
}

CAPO_ROUTE53RESOLVER_CONSTS = {
    "كابو_راوت_53_ريسولفير_يرورس_اكسيس_دينيد_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.access_denied_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ثروتلينج_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.throttling_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_حد_يكسيديد_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.limit_exceeded_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_نوت_فاوند_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.resource_not_found_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ونافيلابل_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.resource_unavailable_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_يكسيستس_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.resource_exists_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ريساورك_ين_وس_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.resource_in_use_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_سيرفيك_كوتا_يكسيديد_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.service_quota_exceeded_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_فاليداتيون_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.validation_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_كونفليكت_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.conflict_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ونكنون_ريساورك_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.unknown_resource_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ينتيرنال_سيرفيك_خطأ_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.internal_service_error_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_التالي_توكين_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.invalid_next_token_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_باراميتير_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.invalid_parameter_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_بوليسي_دوكومينت_TYPE_تشيكينج": "capo_route53resolver.errors.invalid_policy_document.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_تاج_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.invalid_tag_exception.TYPE_CHECKING",
    "كابو_راوت_53_ريسولفير_يرورس_ينفاليد_ريكويست_استثناء_TYPE_تشيكينج": "capo_route53resolver.errors.invalid_request_exception.TYPE_CHECKING",
}

IMPORT_MODULES = ['capo_route53resolver', 'capo_route53resolver.errors.access_denied_exception', 'capo_route53resolver.errors.conflict_exception', 'capo_route53resolver.errors.internal_service_error_exception', 'capo_route53resolver.errors.invalid_next_token_exception', 'capo_route53resolver.errors.invalid_parameter_exception', 'capo_route53resolver.errors.invalid_policy_document', 'capo_route53resolver.errors.invalid_request_exception', 'capo_route53resolver.errors.invalid_tag_exception', 'capo_route53resolver.errors.limit_exceeded_exception', 'capo_route53resolver.errors.resource_exists_exception', 'capo_route53resolver.errors.resource_in_use_exception', 'capo_route53resolver.errors.resource_not_found_exception', 'capo_route53resolver.errors.resource_unavailable_exception', 'capo_route53resolver.errors.service_quota_exceeded_exception', 'capo_route53resolver.errors.throttling_exception', 'capo_route53resolver.errors.unknown_resource_exception', 'capo_route53resolver.errors.validation_exception']
IMPORT_CHECK = r"(?<![\w.])(?:capo_route53resolver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAPO_ROUTE53RESOLVER_HELP = [
    "# capo_route53resolver - مكتبة capo_route53resolver للغة APL",
]

_CAPO_ROUTE53RESOLVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _capo_route53resolver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAPO_ROUTE53RESOLVER_CONSTS:
        return CAPO_ROUTE53RESOLVER_CONSTS[word]
    if word in CAPO_ROUTE53RESOLVER_FUNCS:
        return CAPO_ROUTE53RESOLVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAPO_ROUTE53RESOLVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAPO_ROUTE53RESOLVER_TOKEN.sub(_capo_route53resolver_replace, text)
