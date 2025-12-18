#include <stdio.h>
#include <string.h>
#include <strings.h>
#include <stdlib.h>
#include <ctype.h>
#include <time.h>
#include <stdbool.h>

#define GREEN   "\033[102m"
#define YELLOW  "\033[103m"
#define RED     "\033[101m"
#define RESET   "\033[0m"

typedef struct node
{
    char word[45];
}
node;
unsigned int N = 50;
node *table[50];

bool load(const char *library);
bool check(char *word, char *answer, char *random);
int print_word(char *ans, char *word, int length);

int main(int argc, char *argv[])
{
    if (argc != 3)
    {
        printf("USAGE: game.exe keys/key[1 TO 4].txt [NUMBER OF WORDS]\n");
        return 1;
    }
    int input = atoi(argv[2]);
    if (input > 50 || input == 0)
    {
        printf("Invalid range. 0 < input < 50\n");
        return 2;
    }

    const char *library = argv[1];
    bool open = load(library);
    if (!open)
    {
        printf("Could not load library.\n");
        return 3;
    }
    int score = 0;

    for (int i = 0; i < input; i++)
    {
        srand(time(NULL));
        char *WORD = table[i]->word;

        int len = strlen(WORD);

        char *random = malloc(sizeof(char)*len+1);
        random = strcpy(random, WORD);
        char tmp;
        int n;
        for (int j = 0; j < len; j++)
        {
            n = rand()%len;
            tmp = random[n];
            random[n] = random[j];
            random[j] = tmp;
        }

        printf("Word %i:\n%s\n", i+1, random);

        char answer[46];
        while (true)
        {
            scanf("%s", answer);
            if (strlen(answer) == strlen(WORD))
            {
                for (int c = 0; c < strlen(WORD); c++)
                {
                    if (!isalpha(answer[c]))
                    {
                        printf("Invalid input!\nTry again: ");
                    }
                }
                break;
            }
            else
            {
                printf("Length of answer does not match length of word!\nTry again: ");
            }
        }

        if (check(WORD, answer, random) == true)
        {
            score++;
        }
        else
        {
            score += 0;
        }
        free(random);
    }

    for (int i = 0; i < N; i++)
    {
        free(table[i]);
    }

    printf("Score: %i out of %i\n", score, input);
    if (score == input)
    {
        printf("FULL MARKS\n");
    }
    else if (score <= input/2)
    {
        printf("FAIL\n");
    }
    else
    {
        printf("PASS\n");
    }
    return 0;
}

bool load(const char *library)
{
    char buffer[46];
    FILE *initial = fopen(library, "r");
    if (initial == NULL)
    {
        return false;
    }
    int n = 0;
    int array[N];
    int a, b, TMP;
    srand(time((NULL)));
    for (a = 0; a < N; a++)
    {
        array[a] = a;
    }
    for(a = 0; a < N; a++)
    {
        b = rand()%N;
        TMP = array[b];
        array[b] = array[a];
        array[a] = TMP;
    }
    while(fscanf(initial, "%s", buffer) == 1)
    {
        node *new = malloc(sizeof(node));
        if (new == NULL)
        {
            return false;
        }
        strcpy(new->word, buffer);
        table[array[n]] = new;
        n++;
    }
    fclose(initial);
    return true;
}

bool check(char *word, char *answer, char *random)
{
    if (strcasecmp(word, answer) == 0)
    {
        int length = strlen(word);
        int buffer = print_word(answer, word, length);
        printf("Correct\n\n");
        return true;
    }
    else
    {
        int tries = 2;
        int length = strlen(word);
        int buffer = print_word(answer, word, length);
        while (tries > 0)
        {
            printf("Wrong answer, try again (%i more try/tries)\n%s\n", tries, random);
            tries--;
            char ans[46];
            bool check = false;
            while (!check)
            {
                scanf("%s", ans);
                bool check2 = false;
                for (int z = 0; z < strlen(ans); z++)
                {
                    if (!isalpha(ans[z]))
                    {
                        check2 = true;
                    }
                }
                if (strlen(ans) == length && check2 == false)
                {
                    check = true;
                    tries--;
                }
                else if (strlen(ans) != length)
                {
                    printf("Length of answer does not match length of word!\nTry again: ");
                    tries++;
                }
                else
                {
                    printf("Invalid input!\nTry again: ");
                    tries++;
                }
            }
            int score = print_word(ans, word, length);
            if (score == length)
            {
                return true;
                printf("Correct\n\n");
                break;
            }
        }
        printf("Wrong answer, correct answer is %s\n", word);
        return false;
    }
}

int print_word(char *ans, char *word, int length)
{
    int points = 0;
    int count[25];
    int list = 25;
    while (list > 0)
    {
        list--;
        count[list] = 0;
    }
    for (int j = 0; j < length; j++)
        {
            ans[j] = tolower(ans[j]);
            count[word[j] - 97]++;
        }
    bool close;
    for (int i = 0; i < length; i++)
    {
        for (int y = 0; y < length; y++)
        {
            if (ans[i] == word[y])
            {
                close = true;
                break;
            }
        }
        if (ans[i] == word[i])
        {
            printf(GREEN "%c" RESET, ans[i]);
            count[word[i] - 97]--;
            points++;
        }
        else if (close == true && count[ans[i] - 97] > 0)
        {

            printf(YELLOW "%c" RESET, ans[i]);
            count[ans[i] - 97]--;
        }
        else if (ans[i] != word[i])
        {
            printf(RED "%c" RESET, ans[i]);
        }
        else if (count[ans[i] - 97] <= 0)
        {
            printf(RED "%c" RESET, ans[i]);
        }
    }
    printf("\n");
    return points;
}