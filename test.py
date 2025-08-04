import matplotlib.pyplot as plt
import pandas as pd

plt.style.use('bmh')
df=pd.read_csv('train_new.csv')

age_filtered= df[(df['Age']>=20)& (df['Age']<=30)]
male_filetered=df[(df['Sex']=='male')]
female_filetered=df[(df['Sex']=='female')]

survived_count=(age_filtered['Survived']==1).sum()
unsurvived_count=(age_filtered['Survived']==0).sum()
total_count=len(age_filtered)

total_count_of_female=len(female_filetered)
total_count_of_male=len(male_filetered)

survived_count_female=(female_filetered['Survived']==1).sum()
survived_count_male=(male_filetered['Survived']==1).sum()

unsurvived_count_female=(female_filetered['Survived']==0).sum()
unsurvived_count_male=(male_filetered['Survived']==0).sum()

survival_percentage = round((survived_count / total_count) * 100)
unsurvival_percentage = round((unsurvived_count / total_count) * 100)

survival_percentage_female = round((survived_count_female / total_count_of_female) * 100)
unsurvival_percentage_female = round((unsurvived_count_female / total_count_of_female) * 100)

survival_percentage_male = round((survived_count_male/ total_count_of_male) * 100)
unsurvival_percentage_male = round((unsurvived_count_male / total_count_of_male) * 100)
print(f"Survival percentage (age 20–30): {survival_percentage}%")
print(f"Unsurvival percentage (age 20–30): {unsurvival_percentage}%\n")

print(f"Survival percentage of female: {survival_percentage_female}%")
print(f"Unsurvival percentage of female: {unsurvival_percentage_female}%\n")

print(f"Survival percentage of male: {survival_percentage_male}%")
print(f"Unsurvival percentage of male: {unsurvival_percentage_male}%\n")


# plt.pie(
#     [survived_count, unsurvived_count],
#     labels=[f'Survived ({survival_percentage}%)', f'Unsurvived( {unsurvival_percentage}%)'],
#     colors=['green', 'red'],
# )
# plt.title('Survival Rate (Age 20–30)')
# plt.show()

plt.pie(
    [survived_count, unsurvived_count],
    labels=[f'Survived ({survival_percentage_male}%)', f'Unsurvived( {unsurvival_percentage_male}%)'],
    colors=['green', 'red'],
)
plt.title('Survival Rate (in Male)')
plt.show()

# plt.pie(
#     [survived_count, unsurvived_count],
#     labels=[f'Survived ({survival_percentage_female}%)', f'Unsurvived( {unsurvival_percentage_female}%)'],
#     colors=['green', 'red'],
# )
# plt.title('Survival Rate (in Female)')
# plt.show()