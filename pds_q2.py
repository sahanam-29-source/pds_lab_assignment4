def delVowels(s):
    result = ""
    vowels = "aeiouAEIOU"

    for ch in s:
        if ch not in vowels:
            result += ch

    return result


# Sample Output
print(delVowels('SfgEtfjofubjiekp'))   # Sfgtfjfbjkp
print(delVowels('aEiOu'))              # ''