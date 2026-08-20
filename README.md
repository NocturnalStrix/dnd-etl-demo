# Dungeons and Dragons ETL Mini Project
A python mini project i made for fun to demonstrate my understanding of the extract, transform, load concept, a concept that is integral to the work of a Data Engineer.

## What it does?
This mini project takes in the pdf character sheet from the official DnD Beyond website, where when you finish making a character, you have the option to export your character to a pdf. The project takes that pdf file and takes it through the ETL process which reads the pdf file, transforming it into python dictionary data structure, then loads it into a csv (currently)

## How to use?
1. Create a new character for free, in the official DnD Beyond website (which will be linked at the bottom).
2. Export to pdf.
3. Put the pdf you want into the data folder of this repository.
4. Run the program.

## Plans for improvement / future?
Currently, the program can only load the data to a csv format. I plan on reformatting the process to be more modular (that's what the empty modules folder is for) using python classes as soon as i learn and understand more about them. Using that knowledge i'd like to add more data storage options by loading onto a DB like mongoDB for starters, since it's a non-relational database, it should be easier to load the data into a mongo document rather than a relational database. After that, i'd like to try using a relational database down the line, designing the schema and so on, i hope i can learn well in this process.

## Necessary links
[DnD Beyond](https://www.dndbeyond.com/en)