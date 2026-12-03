"""표준 입력을 읽어 줄·낱말·글자 수를 한 줄로 찍는다."""
import argparse
import string
import sys


def count(text):
    """(줄, 낱말, 글자) 수. 줄은 개행 문자 수, wc와 같다."""
    return text.count("\n"), len(text.split()), len(text)


def main(argv=()):
    parser = argparse.ArgumentParser(prog="wordcount")
    parser.add_argument("--chars-only", action="store_true", help="글자 수만 찍는다")
    parser.add_argument("--lines-only", action="store_true", help="줄 수만 찍는다")
    parser.add_argument("--words-only", action="store_true", help="낱말 수만 찍는다")
    parser.add_argument("--bytes-only", action="store_true", help="UTF-8 바이트 수만 찍는다")
    parser.add_argument("--max-line", action="store_true", help="가장 긴 줄의 글자 수만 찍는다")
    parser.add_argument("--min-line", action="store_true", help="가장 짧은 줄의 글자 수만 찍는다")
    parser.add_argument("--blank", action="store_true", help="빈 줄 수만 찍는다")
    parser.add_argument("--tabs", action="store_true", help="탭 문자 수만 찍는다")
    parser.add_argument("--spaces", action="store_true", help="공백 문자 수만 찍는다")
    parser.add_argument("--digits", action="store_true", help="숫자 문자 수만 찍는다")
    parser.add_argument("--upper-count", action="store_true", help="대문자 수만 찍는다")
    parser.add_argument("--lower-count", action="store_true", help="소문자 수만 찍는다")
    parser.add_argument("--vowels", action="store_true", help="모음 수만 찍는다")
    parser.add_argument("--punct", action="store_true", help="ASCII 문장 부호 수만 찍는다")
    args = parser.parse_args(list(argv))
    text = sys.stdin.read()
    lines, words, chars = count(text)
    if args.chars_only:
        print(chars)
    elif args.lines_only:
        print(lines)
    elif args.words_only:
        print(words)
    elif args.bytes_only:
        print(len(text.encode("utf-8")))
    elif args.max_line:
        print(max(map(len, text.splitlines()), default=0))
    elif args.min_line:
        print(min(map(len, text.splitlines()), default=0))
    elif args.blank:
        print(sum(line == "" for line in text.splitlines()))
    elif args.tabs:
        print(text.count("\t"))
    elif args.spaces:
        print(text.count(" "))
    elif args.digits:
        print(sum(char.isdigit() for char in text))
    elif args.upper_count:
        print(sum(char.isupper() for char in text))
    elif args.lower_count:
        print(sum(char.islower() for char in text))
    elif args.vowels:
        print(sum(char in "aeiouAEIOU" for char in text))
    elif args.punct:
        print(sum(char in string.punctuation for char in text))
    else:
        print(f"{lines} {words} {chars}")


if __name__ == "__main__":
    main(sys.argv[1:])
