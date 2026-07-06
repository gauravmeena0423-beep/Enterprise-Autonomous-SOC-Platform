/* ==============================================================================
   ENTERPRISE SOC & DFIR PLATFORM — YARA THREAT HUNTING & DFIR RULE
   ==============================================================================
   Module: detections/yara/rule_01_webshell_php_eval.yar
   Layer Mapping: Section 08 (Detection), Section 11 (DFIR) & Section 14 (Honeypot)
   Description: Detects obfuscated PHP and ASPX webshells, memory resident
                backdoors, and command injection wrappers (MITRE ATT&CK T1505.003).
   ============================================================================== */

rule Enterprise_SOC_PHP_ASPX_Webshell_Obfuscated {
    meta:
        author = "Enterprise SOC & DFIR Detection Engineering Team"
        date = "2026-07-04"
        description = "Detects obfuscated eval(), base64 decoding, and system execution wrappers typical of webshells deployed on web servers or honeypots."
        severity = "CRITICAL"
        mitre_attck = "T1505.003 (Server Software Component: Web Shell)"
        wazuh_fim_trigger = "true"

    strings:
        // PHP Execution & Obfuscation Signatures
        $php_eval = /eval\s*\(\s*(base64_decode|gzinflate|str_rot13|rawurldecode)\s*\(/ i
        $php_exec = /(system|passthru|exec|shell_exec|popen|proc_open)\s*\(\s*\$_(GET|POST|REQUEST|COOKIE|HEADER)/ i
        $php_assert = /assert\s*\(\s*\$_(GET|POST|REQUEST)\s*\[/ i
        $php_payload_magic = "<?php" nocase

        // ASPX / .NET Backdoor Signatures
        $aspx_cmd = /System\.Diagnostics\.Process\.Start\s*\(\s*["'](cmd|powershell|sh|bash)["']/ i
        $aspx_eval = /(eval|Execute|Run)\s*\(\s*Request\[["'](cmd|exec|code)["']\]\s*\)/ i
        $aspx_magic = "<%@" nocase

        // Common Webshell Tool Strings
        $tool_c99 = "c99sh_root" nocase
        $tool_r57 = "r57shell" nocase
        $tool_b374k = "b374k" nocase
        $tool_china = "chopper" nocase

    condition:
        // Match either PHP webshell patterns, ASPX webshell patterns, or known tool signatures
        ($php_payload_magic and ($php_eval or $php_exec or $php_assert)) or
        ($aspx_magic and ($aspx_cmd or $aspx_eval)) or
        any of ($tool_*)
}
