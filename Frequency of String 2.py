def frequency_analyzer(string):
  word_list=list(string)
  
  frequency_dict={}

  for character in word_list:
    if character==" ":
      continue
    if character in frequency_dict:
      frequency_dict[character] +=1
    else:
      frequency_dict[character]=1
  
  for char, count in frequency_dict.items():
     print(f"{char}: {count}")

  return frequency_dict

result = frequency_analyzer("HELLO WORLD")
print(result)