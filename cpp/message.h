#ifndef MESSAGE_H
#define MESSAGE_H
#include <iostream>
#include <string>

class message
{
    public:
        void encrypt(std::string messageToEncrypt, int setShift);
        void decrypt() const;
        static std::string shiftText(const std::string& text, int shift);

    private:
        std::string stre;
        int setShift = 0;
};

#endif // MESSAGE_H
