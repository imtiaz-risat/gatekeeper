import re
from enum import Enum
from .errors import ModelIssue, IssueCode
from dataclasses import dataclass

class TokenType(Enum):
    NAME = "name"
    KEYWORD = "keyword"
    LPAREN = "("
    RPAREN = ")"
    DOT = "."
    EOF = "end of expression"

PUNCTUATIONS : dict[str, TokenType] = {
    "(" : TokenType.LPAREN,
    ")" : TokenType.RPAREN,
    "." : TokenType.DOT,
}

RESERVED_WORDS = {"or", "and", "but", "not"}

@dataclass
class Token:
    type : TokenType
    value : str


def tokenize(expression: str):
    tokens : list[Token] = []
    issues : list[ModelIssue] = []

    i, n = 0, len(expression)
    while i < n:
        ch = expression[i]

        if ch in " \t\r":
            i += 1
            continue
        if ch in PUNCTUATIONS:
            tokens.append(Token(PUNCTUATIONS[ch], ch))
            i += 1
            continue

        word = re.match(r"[A-Za-z0-9_]+", expression[i:])
        if word:
            value = word.group()
            if value in RESERVED_WORDS:
                tokens.append(Token(TokenType.KEYWORD, value))
            else:
                match = re.fullmatch(r"[a-z][a-z0-9_]{0,63}", value)
                if match:
                    tokens.append(Token(TokenType.NAME, value))
                else:
                    issues.append(ModelIssue(IssueCode.INVALID_NAME, f"invalid name '{value}': use a-z, 0-9 and _, start with a letter"))

            i += word.end()
            continue

        issues.append(ModelIssue(IssueCode.SYNTAX_ERROR, f"unexpected character: {ch}"))

        i += 1

    tokens.append(Token(TokenType.EOF, ""))
    return tokens, issues
