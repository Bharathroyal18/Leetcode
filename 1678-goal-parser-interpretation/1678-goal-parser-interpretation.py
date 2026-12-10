class Solution:
    def interpret(self, command: str) -> str:

        ans=""

        for i in range(len(command)):
            if command[i]=="G":
                ans=ans+"G"
            elif command[i:i+2]=="()":
                ans=ans+"o"
            elif command[i:i+4]=="(al)":
                ans=ans+"al"
        
        return ans
        