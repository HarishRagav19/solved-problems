# #paragraph = "Bob hit a ball, the hit BALL flew far after it was hit."
# paragraph = 'a.'
# banned = 'hit'
#
# formatted_paragraph = paragraph.lower()
# formatted_banned = banned.lower()
#
# # print("The Formatted paragraph:", formatted_paragraph)
# # print("The Formatted banned word:", formatted_banned)
#
## String is converted to list
# l1 = formatted_paragraph.split(' ')
# #print(l1)
#
# ##logic to remove the extra's
# for i in range(len(l1)):
#     l1[i] = l1[i].strip(',.!')
# #print(l1)
#
# ## banned word removed from the list.
# for i in range(len(l1)):
#     if formatted_banned in l1:
#         l1.remove(formatted_banned)
# #print(l1)
#
# ##Common word count logic
# common_word_count = []
# for i in range(len(l1)):
#         common_word_count.append(l1.count(l1[i]))
# #print(common_word_count)
#
# ##finding the highest occurrence
# max_occurred_index = common_word_count.index(max(common_word_count))
# #print(max_occurred_index)
#
# #Output
# print(l1[max_occurred_index])    -> Solved passed 16 testcases stuck in one area where the banned input as 2 inputs.

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#paragraph = "Bob. hIt, baLl"
#banned = ["bob", "hit"]

#paragraph = "Bob hit a ball, the hit BALL flew far after it was hit."
#banned = ["hit"]

#paragraph = 'a.'
#banned = []



# paragraph = "a b.b"
# banned = []
# formatted_paragraph = paragraph.lower()
#
# ## String is converted to list
# l1 = formatted_paragraph.split(' ')
#
# ##logic to remove the extra's
# for i in range(len(l1)):
#     l1[i] = l1[i].strip(',.!')
# #print(l1)
#
# ##modifying the banned list in lowercase this is only for safer side
# for i in range(len(banned)):
#     banned[i]= banned[i].lower()
# #print(banned)
#
# ## banned word removed from the list.
# for i in l1.copy():
#     if i in banned:
#         l1.remove(i)
# #print(l1)
#
# # ##Common word count logic
# common_word_count = []
# for i in range(len(l1)):
#         common_word_count.append(l1.count(l1[i]))
# #print(common_word_count)
#
# # ##finding the highest occurrence
# max_occurred_index = common_word_count.index(max(common_word_count))
# # print(max_occurred_index)
#
# # #Output
# print(l1[max_occurred_index]) #-> Passed 32 cases still 20 test cases failed

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# paragraph = "a b.b"
# banned = []

# paragraph = "Bob. hIt, baLl"
# banned = ["bob", "hit"]
#
# formatted_paragraph = paragraph.lower()
#
# ## String is converted to list
# l1 = formatted_paragraph.split(' ')
# print(l1)
#
# ##logic to remove the extra's
# l2 = []
# for i in l1:
#     i = i.replace(',', ' ')
#     i = i.replace('.', ' ')
#     i = i.replace('!', ' ')
#     i = i.replace('?', ' ')
#     i = i.replace('/', ' ')
#     i = i.replace('*', ' ')
#     l2.extend(i.split())
# print(l2)
#
# ##modifying the banned list in lowercase this is only for safer side
# for i in range(len(banned)):
#     banned[i]= banned[i].lower()
# print(banned)
#
# ## banned word removed from the list.
# for i in l2.copy():
#     if i in banned:
#         l2.remove(i)
# print(l1)
#
# # ##Common word count logic
# common_word_count = []
# for i in range(len(l2)):
#         common_word_count.append(l2.count(l2[i]))
# print(common_word_count)
#
# # ##finding the highest occurrence
# max_occurred_index = common_word_count.index(max(common_word_count))
# print(max_occurred_index)
#
# # #Output
# print(l2[max_occurred_index])

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# paragraph = "L, P! X! C; u! P? w! P. G, S? l? X? D. w? m? f? v, x? i. z; x' m! U' M! j? V; l. S! j? r, K. O? k? p? p, H! t! z' X! v. u; F, h; s? X? K. y, Y! L; q! y? j, o? D' y? F' Z; E? W; W' W! n! p' U. N; w? V' y! Q; J, o! T? g? o! N' M? X? w! V. w? o' k. W. y, k; o' m! r; i, n. k, w; U? S? t; O' g' z. V. N? z, W? j! m? W! h; t! V' T! Z? R' w, w? y? y; O' w; r? q. G, V. x? n, Y; Q. s? S. G. f, s! U? l. o! i. L; Z' X! u. y, Q. q; Q, D; V. m. q. s? Y, U; p? u! q? h? O. W' y? Z! x! r. E, R, r' X' V, b. z, x! Q; y, g' j; j. q; W; v' X! J' H? i' o? n, Y. X! x? h? u; T? l! o? z. K' z' s; L? p? V' r. L? Y; V! V' S. t? Z' T' Y. s? i? Y! G? r; Y; T! h! K; M. k. U; A! V? R? C' x! X. M; z' V! w. N. T? Y' w? n, Z, Z? Y' R; V' f; V' I; t? X? Z; l? R, Q! Z. R. R, O. S! w; p' T. u? U! n, V, M. p? Q, O? q' t. B, k. u. H' T; T? S; Y! S! i? q! K' z' S! v; L. x; q; W? m? y, Z! x. y. j? N' R' I? r? V! Z; s, O? s; V, I, e? U' w! T? T! u; U! e? w? z; t! C! z? U, p' p! r. x; U! Z; u! j; T! X! N' F? n! P' t, X. s; q'"
# banned = ["m","i","s","w","y","d","q","l","a","p","n","t","u","b","o","e","f","g","c","x"]

paragraph = "j. t? T. z! R, v, F' x! L; l! W. M; S. y? r! n; O. q; I? h; w. t; y; X? y, p. k! k, h, J, r? w! U! V; j' u; R! z. s. T' k. P? M' I' j! y. P, T! e; X. w? M! Y, X; G; d, X? S' F, K? V, r' v, v, D, w, K! S? Q! N. n. V. v. t? t' x! u. j; m; n! F, V' Y! h; c! V, v, X' X' t? n; N' r; x. W' P? W; p' q, S' X, J; R. x; z; z! G, U; m. P; o. P! Y; I, I' l' J? h; Q; s? U, q, x. J, T! o. z, N, L; u, w! u, S. Y! V; S? y' E! O; p' X, w. p' M, h! R; t? K? Y' z? T? w; u. q' R, q, T. R? I. R! t, X, s? u; z. u, Y, n' U; m; p? g' P? y' v, o? K? R. Q? I! c, X, x. r' u! m' y. t. W; x! K? B. v; m, k; k' x; Z! U! p. U? Q, t, u' E' n? S' w. y; W, x? r. p! Y? q, Y. t, Z' V, S. q; W. Z, z? x! k, I. n; x? z; V? s! g, U; E' m! Z? y' x? V! t, F. Z? Y' S! z, Y' T? x? v? o! l; d; G' L. L, Z? q. w' r? U! E, H. C, Q! O? w! s? w' D. R, Y? u. w, N. Z? h. M? o, B, g, Z! t! l, W? z, o? z, q! O? u, N; o' o? V; S! z; q! q. o, t! q! w! Z? Z? w, F? O' N' U' p? r' J' L; S. M; g' V. i, P, v, v, f; W? L, y! i' z; L? w. v, s! P?"
banned = ["m","q","e","l","c","i","z","j","g","t","w","v","h","p","d","b","a","r","x","n"]

paragraph = paragraph.replace(".", ' ')
paragraph = paragraph.replace("!", ' ')
paragraph = paragraph.replace(':', ' ')
paragraph = paragraph.replace('*', ' ')
paragraph = paragraph.replace('@', ' ')
paragraph = paragraph.replace('#', ' ')
paragraph = paragraph.replace('$', ' ')
paragraph = paragraph.replace('%', ' ')
paragraph = paragraph.replace('^', ' ')
paragraph = paragraph.replace('&', ' ')
paragraph = paragraph.replace('(', ' ')
paragraph = paragraph.replace(')', ' ')
paragraph = paragraph.replace('-', ' ')
paragraph = paragraph.replace('_', ' ')
paragraph = paragraph.replace('+', ' ')
paragraph = paragraph.replace('=', ' ')
paragraph = paragraph.replace('[', ' ')
paragraph = paragraph.replace(']', ' ')
paragraph = paragraph.replace('{', ' ')
paragraph = paragraph.replace('}', ' ')
paragraph = paragraph.replace('<', ' ')
paragraph = paragraph.replace('>', ' ')
paragraph = paragraph.replace('\\', ' ')
paragraph = paragraph.replace(',', ' ')
paragraph = paragraph.replace('?', ' ')
paragraph = paragraph.replace(';', ' ')
paragraph = paragraph.replace('|', ' ')
paragraph = paragraph.replace("'", ' ')
print(paragraph)

formatted_paragraph = paragraph.lower()

## String is converted to list
l1 = formatted_paragraph.split(' ')
#print(l1)

## Removing empty space in the list
for i in l1:
    if i == '':
        l1.remove(i)
print("Empty Space are removed ->" , l1, "With length -> ", len(l1))

##modifying the banned list in lowercase this is only for safer side
for i in range(len(banned)):
    banned[i]= banned[i].lower()
#print(banned)

# ## banned word removed from the list.
for i in l1.copy():
    if i in banned:
        l1.remove(i)
print("List After removing the banned words-> ",l1, "With length -> ", len(l1))

# ##Common word count logic
common_word_count = []
for i in range(len(l1)):
        common_word_count.append(l1.count(l1[i]))
print(common_word_count)


# ##finding the highest occurrence
max_occurred_index = common_word_count.index(max(common_word_count))
print("The maximum occurred index -> ",max_occurred_index)

# #Output
print(l1[max_occurred_index]) # Solved on 5 Dec 2026 with 23 ms