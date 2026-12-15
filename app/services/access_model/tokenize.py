from enum import Enum
from dataclasses import dataclass
import re

class TokenType(Enum):
    NAME = "name"
    KEYWORD = "keyword"
    LBRACE = "{"
    RBRACE = "}"
    LPAREN = "("
    RPAREN = ")"
    COLON = ":"
    PIPE = "|"
    DOT = "."
    EOF = "end of input"

PUNCTUATION : dict[str, TokenType] = {
    "{" : TokenType.LBRACE,
    "}" : TokenType.RBRACE, 
    "(" : TokenType.LPAREN,
    ")" : TokenType.RPAREN,
    ":" : TokenType.COLON,
    "|" : TokenType.PIPE,
    "." : TokenType.DOT
}

@dataclass
class Position():
    line : int
    col: int

@dataclass
class Token():
    type : TokenType
    value : str
    pos : Position

@dataclass
class ModelIssue():
    code : str
    message : str
    pos: Position
    value : str


def tokenize(source : str):
    tokens : list[Token] = []
    issues : list[ModelIssue] = []

    line, col, i = 1, 1, 0
    n = len(source)

    while i < n :
        ch = source[i]
        pos =  Position(line, col)

        if ch == "\n":
            # move to next line
            line, col, i = line + 1, 1, i + 1
            continue
        if ch in " \t\r":
            # whitespace, tab space
            line, col, i = line, col + 1, i + 1
            continue
        if ch in {"(", ")", "{", "}", ":", "|", "."}:
            # any punctuations
            tokens.append(Token(PUNCTUATION[ch], ch, pos))
            line, col, i = line, col + 1, i + 1
            continue

        word = re.match(r"[A-Za-z0-9_]+", source[i:])
        
        if word:
            text = word.group()
            
            if text in {"type", "relation", "permission", "or", "and", "but", "not"}:
                tokens.append(Token(TokenType.KEYWORD, text, pos))
            else:
                match = re.fullmatch(r"[a-z][a-z0-9_]{0,63}", text)
                if match:
                    tokens.append(Token(TokenType.NAME, text, pos))
                else:
                    issues.append(ModelIssue("INVALID_NAME", "Name contains invalid character or pattern", pos, text))
            
            line, col, i = line, col + len(text), i + word.end()
            continue

        issues.append(ModelIssue("SYNTAX_ERROR", "Invalid syntax detected", pos, ch))
        line, col, i = line, col + 1, i + 1

    tokens.append(Token(TokenType.EOF, "", Position(line, col)))
    
    return tokens, issues
