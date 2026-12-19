---
status: pending
tags: []
subject: Community medicine - kpark
topic: Medicine And Social Sciences
up: 137
---

# Family
A **Family** is defined as a group of biologically related individuals living together and eating from a common kitchen. It is considered the basic social unit, the "germinal cell" from which society develops, and constitutes an epidemiological unit for comprehensive medical care.

---

### Classification: Types of Families

Families are classified based on structure and membership.

#### 1. Nuclear Family (Elementary/Unitary Family)
*   **Definition:** Consists of a married couple and their dependent children living together.
*   **Characteristics:**
    *   Universal in human societies.
    *   Husband usually plays the dominant role.
    *   Greater burden on parents for child-rearing due to lack of support from other relatives.
    *   **New Family:** A variant of nuclear family, less than 10 years duration.

#### 2. Joint Family (Extended Family)
*   **Definition:** A group of married couples and their children living together in the same household.
*   **Characteristics:**
    *   **Consanguineous:** All men are related by blood; women are wives/daughters/widows.
    *   **Common Property/Purse:** Income is pooled; expenditure met from a common purse.
    *   **Authority:** Vested in the senior male member (Karta).
    *   **Motto:** "Union is Strength" – provides social security to the old, helpless, and unemployed.

#### 3. Three Generation Family
*   **Definition:** A household containing representatives of three generations (e.g., young couple, their parents, and their children) related by direct descent.
*   **Context:** Common in the West when young couples cannot find separate housing.

#### 4. Problem Family
*   **Definition:** A family that lags behind the rest of the community, where standards of life are far below the accepted minimum.
*   **Characteristics:** Parents unable to meet physical/emotional needs of children. Associated with poverty, illness, mental instability, and marital disharmony.
*   **Result:** Children often become victims of crime, prostitution, and vagrancy.

#### 5. Broken Family
*   **Definition:** Parents have separated, or death has occurred of one or both parents.
*   **Consequence:** Leads to "mental deprivation" in children, potentially causing psychopathic behavior or immature personality.

**Other Types:**
*   **Communal Family:** All members play a part in management (division of labor).
*   **Conjugal Family:** Focus is inwardly on the nuclear partners/children rather than extended kin.

---

### Family Cycle (Phases)

Families are not static; they go through a life cycle. A normal family cycle has **6 phases**,:

| Phase   | Description           | Starting Event         | Ending Event                   |
| :------ | :-------------------- | :--------------------- | :----------------------------- |
| **I**   | Formation             | Marriage               | Birth of 1st Child             |
| **II**  | Extension             | Birth of 1st Child     | Birth of Last Child            |
| **III** | Complete Extension    | Birth of Last Child    | 1st Child leaves home          |
| **IV**  | Contraction           | 1st Child leaves home  | Last Child leaves home         |
| **V**   | Completed Contraction | Last Child leaves home | 1st Spouse dies                |
| **VI**  | Dissolution           | 1st Spouse dies        | Death of survivor (Extinction) |

> [!warning] Diagram Alert
> A flow chart showing the 6 phases of the family cycle moving from Formation to Dissolution

---

### Functions of the Family

The family serves biological, social, and economic needs.

**Mnemonic: "His Status REGRESSES"**
*   **H** - **H**omely life (Residence/Physical care)
*   **S** - **S**ocialization (Transfer point of civilization/culture)
*   **R** - **R**eproduction (Bringing up children)
*   **E** - **E**ducation (Language, customs)
*   **G** - **G**eneration gap bridging
*   **R** - **R**esponsibilities division (Division of labour)
*   **E** - **E**motional support
*   **S** - **S**ocial care (Status, protection)
*   **S** - **S**ocial support (Care of dependent adults)
*   **E** - **E**conomic security (Inheritance, property)
*   **S** - **S**exual activity regulation

---

### Family in Health and Disease (Clinical Relevance)

The family is the "Fulcrum of Health Services".

**1. Child Rearing**
*   Physical care of the dependent young to ensure survival.
*   **Relevance:** Tradition determines nutrition, hygiene, and discipline. Poor rearing leads to malnutrition and infection.

**2. Socialization**
*   Teaching young ones values, culture, and codes of conduct.
*   **Relevance:** Helps individuals function effectively in society. Schools and religion assist in this.

**3. Personality Formation**
*   Family acts as a **"Placenta"**, filtering external influences.
*   **Relevance:** Early family experience determines an individual's capacity to withstand stress and mental health.

**4. Care of Dependent Adults**
*   **Sick/Injured:** Family provides frontline nursing care (often more than hospitals).
*   **Pregnancy:** Care during recognized dependency periods affects maternal/infant mortality.
*   **Aged/Handicapped:** Joint families provide essential support for the elderly.

**5. Stabilization of Adult Personality**
*   Family acts as a **"Shock Absorber"** for life's stresses (injury, death, worry).
*   **Relevance:** Lack of this support contributes to mental illness, alcoholism, and stress diseases like hypertension and peptic ulcer.

**6. Familial Susceptibility to Disease**
*   Members share a **pool of genes** and a **common environment**.
*   **Relevance:**
    *   *Genetic:* Hemophilia, color blindness, diabetes, schizophrenia run in families.
    *   *Infectious:* TB, measles, common cold spread rapidly due to shared environment.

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
