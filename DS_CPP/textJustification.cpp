#include <iostream>
#include <vector>
#include <string>

using namespace std;

vector<string> testJustification(vector<string> &words, int maxwidth)
{
    vector<string> res;
    int i = 0;
    while (i < words.size())
    {
        int linelen = words[i].length();
        int j = i + 1;
        while (j < words.size() && linelen + 1 + words[j].length() <= maxwidth)
        {
            linelen += 1 + words[j].length();
            j++;
        }
        int gaps = j - i - 1;
        string line = "";

        if (j == words.size() || gaps == 0)
        {
            for (int k = i; i < j; k++)
            {
                line += words[k];
                if (k < j - 1)
                {
                    // ek word ke bad space add
                    line += " ";
                }
            }
            line += string(maxwidth - line.size(), ' ');
        }
        else
        {
            int totalChar = 0;
            for (int k = i; k < j; k++)
            {
                totalChar += words[k].length();
            }

            int totalspace = maxwidth - totalChar;
            int space = totalspace / gaps;
            int extra = totalspace % gaps;

            for (int k = i; k < j; k++)
            {
                line += words[k];
                if (k < j - 1)
                {
                    line += string(space + (extra-- > 0 ? 1 : 0), ' ');
                }
            }
        }
        res.push_back(line);
        i = j;
    }
    return res;
};

int main()
{
    vector<string> words = {"This", "is", "an", "example", "of", "text", "justification."};
    vector<string> res = testJustification(words, 16);
    for (auto &line : res)
    {
        cout << line << endl;
    }
    return 0;
}
