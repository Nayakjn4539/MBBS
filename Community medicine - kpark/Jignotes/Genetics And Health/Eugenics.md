---
status: pending
tags:
subject: Community medicine - kpark
topic: Genetics And Health
up: 165.1
Date: 2026-06-12
Time: 10:03
video link:
---
# Eugenics

**Definition:** Proposed by **Sir Francis Galton**, **Eugenics** is a social philosophy and science that advocates the *hereditary improvement of the human race* through controlled selective breeding and genetic manipulation. 

**Aim:** To improve the genetic endowment and composition of the human population.

### Classification of Eugenics
Eugenics is broadly classified into two categories based on its approach to altering population genetics:

**1. Negative Eugenics**
*   **Objective:** The primary aim is to **reduce the frequency of hereditary diseases and disabilities** in the community to as low a level as possible.
*   **Approach:** It is aimed at *lowering fertility* among the genetically disadvantaged.
*   **Methods:** 
    *   Sterilization of individuals suffering from serious hereditary diseases.
    *   Medical Termination of Pregnancy (Abortion).
    *   Various other methods of family planning and contraception.
    *   Genetic counseling (encouraging individuals with defective genes not to procreate).
*   **Historical Misuse:** Hitler sought to improve the German race by killing the weak and defective, which is a universally condemned and unethical form of negative eugenics.
*   **Efficacy:** In spite of eugenic sterilization, new cases of hereditary diseases will continue to arise due to fresh mutations and marital alliances between hidden carriers (heterozygotes).

**2. Positive Eugenics**
*   **Objective:** To improve the genetic composition of the population by encouraging the carriers of **desirable genotypes** to assume the burden of parenthood.
*   **Approach:** Aimed to *encourage reproduction* among the genetically advantaged.
*   **Methods:**
    *   In-vitro fertilization (IVF).
    *   Egg transplants and gene cloning.
    *   Financial and political stimuli.
    *   Targeted demographic analyses.
*   **Limitations & Difficulties:** Positive eugenics has very little practical application currently because:
    1.  The majority of socially valuable traits (e.g., intelligence, positive character features) have a **complex, multifactorial determination** (both genetic and environmental), not a simple Mendelian inheritance.
    2.  We cannot precisely determine which specific gene we transmit to our children.

>[!Warning] Diagram alert: 
>Flowchart illustrating the division of Eugenics into Positive (promoting desirable traits via IVF/cloning) and Negative (reducing defective traits via sterilization/family planning), converging into the ultimate goal of genetic improvement of the human race.

### Eugenics vs. Euthenics
While Eugenics deals with genetic manipulation, **Euthenics** deals with human improvement through altering external factors (environmental manipulation, education, sanitation, etc.). <u>Mere improvement of genotype is of no use unless the improved genotype is given access to a suitable environment (Euthenics) to express itself.</u>

| Feature | Eugenics | Euthenics |
| :--- | :--- | :--- |
| **Definition** | Improvement of human hereditary traits through various forms of intervention. | Improvement of humans through altering external factors and the controllable environment. |
| **Major Focus** | Genetic manipulations. | Environmental manipulations (housing, sanitation, education). |
| **Strategy** | Pre-genetic improvisation. | Post-genetic improvisation. |

### Clinical & Public Health Relevance
*   **Genetic Counseling:** The most immediate and practical service genetics renders in medicine is genetic counseling (prospective and retrospective), which serves as a highly effective tool for negative eugenics.
*   **Prevention of Genetic Disorders:** Identifying heterozygote carriers of diseases like sickle cell anemia or thalassemia, and advising them on the hazards of having affected children if they marry another heterozygote, helps diminish the birth of affected offspring.
*   **Ethical Concerns:** Modern genetic engineering presents severe ethical dilemmas, such as the potential for "designer babies" and the exacerbation of social inequalities where only the wealthy can afford genetically modified traits. 

### Mnemonics to Remember
To easily distinguish the concepts of Eugenics and Euthenics:
**"EUGENe focuses on GENEs, while EUThER focuses on the weaTHER (environment)."**
*(Imagine Eugene is a geneticist manipulating DNA, whereas Euther is an environmentalist changing the surroundings).*

To remember the methods of **Negative Eugenics**: **"SAD"**
*   **S**terilizations of those with severe hereditary diseases.
*   **A**bortions of genetically afflicted fetuses.
*   **D**ebarring reproduction via family planning and counseling.
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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