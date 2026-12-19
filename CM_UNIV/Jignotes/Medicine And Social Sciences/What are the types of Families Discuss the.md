---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 410
---

# What are the types of Families Discuss the

# Types of Families

The family is the basic unit of society and the most powerful example of social cohesion. It serves as a biological, social, cultural, and epidemiological unit. The various types of families include:

*   **<u>Nuclear Family (Elementary/Unitary Family)</u>:** Consists of a married couple and their dependent children living under the same roof. It is universal in all human societies. There is a greater burden on child-rearing responsibilities, but the husband-wife relationship is generally more intimate. 
*   **<u>Joint Family (Extended Family)</u>:** Consists of several married couples and their children living together in the same household. 
    *   All males are related by blood; females are wives, unmarried girls, or widows. 
    *   All property and the family purse are held in common.
    *   Authority is vested in the senior male member.
    *   *Motto:* "Union is strength".
*   **<u>Three-Generation Family</u>:** A household with representatives of three generations related by direct descent living together. 
*   **<u>New Family</u>:** A family of fewer than 10 years in duration consisting of parents and children. It is highly important for targeted family planning studies.
*   **<u>Communal Family</u>:** A family where all of its members play a part in its management, presenting a great example of the division of labor.
*   **<u>Broken Family</u>:** A family where parents have separated, or death has occurred to one or both parents.
*   **<u>Problem Family</u>:** A family that lags behind the rest of the community. Underlying factors include poverty, illness, mental/emotional instability, character defects, and marital disharmony.
*   **<u>Dysfunctional Family</u>:** A family in which conflict, misbehavior, and even abuse occur continually, leading other members to accommodate such actions.
*   **<u>Conjugal Family</u>:** A nuclear family principally focused inwardly, where ties to extended kin are voluntary and based on emotional bonds rather than strict duties.

> [!warning] Diagram Alert
> A flowchart illustrating the classification of families into Nuclear, Joint, and Alternative structures (e.g., Broken, Problem, New), showing their respective sub-components and defining features.

---

# Functions of the Family

The family is a residential, reproductive, and economic unit. Its functions dictate the overall social development of an individual.

🌟 **Mnemonic to remember Family Functions:** ***His Status REGRESSES***

| Letter | Function | Description |
| :--- | :--- | :--- |
| **H** | **H**omely life | Provides a clean, decent home ensuring physical safety and security. |
| **S** | **S**ocialization | Enculturation into society; teaching young ones societal values, culture, and beliefs. |
| **R** | **R**eproduction | Propagation of the family line and bringing up children. |
| **E** | **E**ducation | Teaching language, morals, culture, religion, and habits. |
| **G** | **G**eneration gap bridging | Sharing knowledge, civilization, and culture across generations. |
| **R** | **R**esponsibilities division | Division of labor according to societal norms (e.g., child-rearing vs. earning a livelihood). |
| **E** | **E**motional support | Providing mental support during examinations, accidents, illness, injury, pregnancy, and conflicts. |
| **S** | **S**ocial care | Giving status/family name to members, protecting them from insult, and regulating social activities. |
| **S** | **S**ocial and Economic support | Caring for dependent adults (children, elderly, handicapped, widows). |
| **E** | **E**conomic security | Managing inheritance, family purse, providing food, clothing, shelter, and health care. |
| **S** | **S**exual activity regulation | Fulfilling sexual needs legally while forbidding incest and sibling marriage. |

---

# Role of the Family in Health and Disease

The family is the ultimate epidemiological unit to deal with in community medicine. The health behavior of an individual is heavily shaped by their familial environment. 

**1. Child Rearing** 
The physical care of the dependent young (feeding, nutrition, hygiene, sleep, clothing) varies based on the family's capital resources, level of knowledge, and values. These child-rearing practices directly affect infant survival and future physical health.

**2. Socialization**
The family acts as a "transfer point of civilization." Teaching the young the values, beliefs, and general codes of conduct ensures they develop qualities essential for functioning effectively in society. 

**3. Personality Formation**
The family acts as a "placenta" that filters ill influences and contributes to laying the foundation of physical, mental, and social health. Early family experiences determine a person’s capacity to withstand stress and strain.

**4. Care of Dependent Adults**
*   **The Sick and Injured:** The family provides front-line nursing care for ill or injured members.
*   **Pregnancy and Childbirth:** Financial help, maternal diet, and emotional support profoundly impact maternal morbidity/mortality and perinatal outcomes.
*   **The Aged and Handicapped:** Without family support (especially in joint families), long-term medical care and rehabilitation of the elderly or disabled frequently fail.

**5. Stabilization of Adult Personality**
The family acts as a **"shock absorber"** to the stress and strains of life (financial worries, illness, tension). It provides a safe space for the release of tension, thus maintaining a stable mental equilibrium. Lack of this support can lead to stress-related diseases like peptic ulcer, hypertension, and colitis.

**6. Familial Susceptibility to Disease**
Family members share a *pool of genes* and a *common environment*. 
*   **Genetic:** Conditions like hemophilia, color blindness, diabetes mellitus, and schizophrenia frequently run in families.
*   **Environmental:** Families provide the playground for communicable diseases (e.g., Tuberculosis, scabies, measles, diarrheal diseases) to spread rapidly due to shared living spaces.

**7. Broken and Problem Families**
Broken and problem families severely impact pediatric and adolescent mental health. Children raised in these environments face "mental deprivation" and are more likely to display psychopathic behavior or immature personalities.

🌟 **Mnemonic for the outcomes of Broken/Problem Families:** ***Broken Family Children Show Crime, Substance use, Prostitution***.
They drift toward anti-social activities like gambling, crime, drug addiction, and vagrancy.

> **Clinical Relevance:** 
> When treating chronic illnesses (e.g., Tuberculosis or Leprosy), the family’s socioeconomic status, overcrowding, and dietary practices directly dictate the prognosis and treatment compliance. Contact tracing within the family unit is the primary step for controlling communicable diseases. In psychiatry, assessing family dynamics (Broken/Dysfunctional family) is imperative for diagnosing and treating childhood behavioral disorders and juvenile delinquency.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
