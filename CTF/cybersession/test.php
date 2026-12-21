<?php

$sessionToken = "17977114775475";
$values = [
    $sessionToken,
    "17977114775474",
    "0",
    "0e123",
    "TOKEN"
];

foreach ($values as $value) {
    $matchesLiteral = ($value == "TOKEN");
    $differsFromSession = ($value != $sessionToken);
    $blocked = $matchesLiteral || $differsFromSession;

    printf(
        "Input: %s | == TOKEN: %s | != session: %s | blocked: %s\n",
        $value,
        $matchesLiteral ? "true" : "false",
        $differsFromSession ? "true" : "false",
        $blocked ? "true" : "false"
    );
}
