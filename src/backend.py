import json
from github import Auth, Github


class Backend:
    """Class for all the backend logic."""

    def __init__(self, Pat):
        self.Pat = Pat
        self.auth = Auth.Token(self.Pat)
        self.g = Github(auth=self.auth)
        # Repository list to save all the self.user.login repositories
        self.repo_list = []

    def repositories_list(self):
        self.user = self.g.get_user()
        for repos in self.user.get_repos():
            splits = repos.full_name.split("/")
            if splits[0] == self.user.login:
                self.repo_list.append(splits[1])

    def save_pat(self):
        with open("data/config.json", "r") as file:
            data = json.load(file)

        data = {"pat_key": self.Pat, "github_user": self.user.login}

        with open("data/config.json","w") as file:
            json.dump(data, file, indent=4)

        print('SUCCESS: Data Saved to "data/config.json"!')

    # testing methods:
    def display_repositories(self):
        if self.repo_list:
            for repos in self.repo_list:
                print(f"+ {repos}")
        else:
            print("ERROR: Initiate .repositories_list() first!")


instance = Backend(
    "<keyhere(PAT)>"
)
instance.repositories_list()
instance.display_repositories()
instance.save_pat()
