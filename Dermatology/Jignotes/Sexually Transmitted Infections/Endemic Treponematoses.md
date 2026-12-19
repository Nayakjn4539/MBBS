---
status: pending
tags: []
subject: Dermatology
topic: Sexually Transmitted Infections
up: 114
---
# Endemic Treponematoses

### Endemic Treponematoses (Nonvenereal Treponematoses)

The endemic treponematoses are a group of chronic, nonvenereal bacterial infections that share striking epidemiologic, morphologic, and pathologic features with venereal syphilis. 

#### Core Characteristics
*   **Target Population:** Primarily affects children younger than 15 years.
*   **Mode of Transmission:** Direct person-to-person skin contact or fomite transmission (e.g., sharing a drinking vessel). 
*   **Disease Course:** Biphasic, divided into early stages (infectious, lasting for approximately 5 years) and late stages, separated by periods of latency. 
*   **Pathology:** The histology is virtually identical to that of venereal syphilis. 

**Mnemonic:** To remember the major differences between venereal syphilis and the endemic treponematoses, remember the **"3 NOs"**:
1.  **NO** cardiovascular involvement
2.  **NO** [[AIDS#Central Nervous System Involvement|central nervous system involvement]] (CNS)
3.  **NO** congenital disease (no transplacental transmission)

#### Classification and Etiologic Agents

| Disease | Causative Organism | Primary Tissues Involved |
| :--- | :--- | :--- |
| **Yaws** | *Treponema pallidum subspecies pertenue* (or *Treponema pertenue*) | Skin, bones |
| **Bejel (Endemic Syphilis)** | *Treponema pallidum subspecies endemicum* | Skin, oral mucosa, skeletal system |
| **Pinta** | *Treponema carateum* | Skin only (spares bones and mucosa) |

**Mnemonic:** Match the disease to the organism using **"Your Pet Bear Eats Pine Cones"**:
*   **Y**our **P**et = **Y**aws (*T. **p**ertenue*)
*   **B**ear **E**ats = **B**ejel (*T. **e**ndemicum*)
*   **P**ine **C**ones = **P**inta (*T. **c**arateum*)

---

### Specific Disease Profiles

#### 1. Yaws
*   **Epidemiology:** Found primarily in tropical regions. 
*   **Clinical Features:**
    *   **Early Yaws:** Presents with epidermal edema, acanthosis, papillomatosis, and neutrophilic intraepidermal microabscesses.
    *   **Late/Tertiary Yaws:** Shows features identical to the gumma of [[Syphilis|tertiary syphilis]]. 
    *   **Key Indicator:** The presence of keratoderma palmaris et plantaris (thickening of the palms and soles) in an individual from an endemic region is highly suggestive of the disease.
    
> [!warning] Diagram Alert
> flowchart showing the progression of yaws from the primary inoculation papule to secondary disseminated lesions and finally tertiary destructive gummas of the skin and bones

#### 2. Bejel (Endemic Syphilis)
*   **Transmission:** Mouth-to-mouth via kissing or use of contaminated drinking vessels. 
*   **Clinical Features:**
    *   **Primary Lesions:** Rare, typically go undetected within the oropharyngeal mucosa.
    *   **Secondary Lesions:** 
        *   Oral lesions resembling mucous patches (shallow, relatively painless ulcerations).
        *   Associated with laryngitis.
        *   split papules at the corners of the mouth and angular cheilitis.
        *   condylomatous lesions in moist skin folds (e.g., axillae, groin).
        *   A nonpruritic, generalized papular eruption.
    *   **Systemic Findings:** Generalized lymphadenopathy is common.
    *   **Skeletal Involvement:** osteoperiostitis of the long bones, which characteristically causes severe nocturnal leg pains.

#### 3. Pinta
*   **Clinical Features:** 
    *   The mildest of the three, strictly limited to the skin. It does **not** involve the bones or mucosal surfaces.
    *   Characterized by a late dyschromic stage (irregular pigmentation and depigmentation of the skin).

---

### Diagnosis and Investigations

The causative spirochetes of the endemic treponematoses are morphologically indistinguishable from *[[Treponema pallidum]]* under the microscope.
*   **Microscopy:** darkfield examination demonstrating spirochetes in exudates from early lesions (primary and secondary stages) confirms the presence of pathogenic Treponema.
*   **Serology:** Patients will have a reactive VDRL test or RPR test (these non-treponemal tests are indistinguishable from positive venereal syphilis serology).
*   **Clinical Context:** Diagnosis heavily relies on typical clinical appearance combined with a history of living in a known endemic region.

---

### Treatment and Eradication Strategies

Medical management aims to cure the infection and prevent tertiary complications. Public health strategies are vital due to the highly contagious nature of the early stages among children.

*   **Pharmacotherapy:**
    *   **First-line:** Single-dose oral [[azithromycin]].
    *   **Alternative:** Intramuscular benzathine benzylpenicillin.
*   **WHO Eradication Strategies:**
    1.  Mass screening of the entire population within endemic areas.
    2.  Prompt diagnosis and treatment of patients at health services and via community outreach.
    3.  Implementation of health education programs.
    4.  Improved public hygiene (emphasizing soap and water).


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
