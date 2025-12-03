def frequency_analyzer(string):
  word_list=list(string)
  printed=set()

  for character in word_list:
    if character ==" ":
      continue

    if character not in printed:
      frequency=0
      for i in word_list:
        if character==i:
          frequency+=1
      print(f"{character}:{frequency}", end=" ")
      printed.add(character)

result=frequency_analyzer("HELLO WORLD")

 
