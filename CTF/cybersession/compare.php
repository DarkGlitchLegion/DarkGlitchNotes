<?php

$session_token = "17977114775475";

$tests = [
    "17977114775475",
    "17977114775474",
    "TOKEN",
    "0",
    "0e123"
];

foreach ($tests as $input) {
    echo "Input: $input\n";

    var_dump($input == "TOKEN");
    var_dump($input != $session_token);

    echo "----------------\n";
}
