rule Enterprise_SOC_Webshell_Eval_Detector {
    meta:
        description = "Detects obfuscated PHP and ASPX webshell execution payloads"
        author = "Enterprise SOC Engineering"
        date = "2026-07-04"
        severity = "CRITICAL"
    strings:
        $php_eval = /eval\s*\(\s*base64_decode\s*\(/ nocase
        $php_cmd = "passthru($_GET[" ascii
        $php_exec = "shell_exec($_POST[" ascii
        $aspx_cmd = "<%@ Page Language=\"C#\" %><% System.Diagnostics.Process.Start(" ascii
    condition:
        any of ($php_*) or $aspx_cmd
}
