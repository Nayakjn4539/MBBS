---
status: pending
tags: []
subject: Obstetrics
topic: Diseases Of The Fetus And The Newborn
up: 238
---

# Neonatal Sepsis

Neonatal sepsis refers to a systemic infection occurring in an infant during the first 28 days of life. It is a major cause of perinatal morbidity and mortality and can present with subtle, non-specific signs, making early diagnosis and management highly critical. 

#### Pathogenesis and Routes of Transmission
The acquisition of the infection by the neonate can occur at different stages of the perinatal period.

*   **Antenatal (In Utero) Infection:**
    *   Typically occurs secondary to **amnionitis** following the [[premature rupture of membranes]].
    *   The fetus is infected via aspiration or ingestion of the infected [[amniotic fluid]].
    *   Infants infected in utero often present with unexplained depression and [[acidosis]] immediately at birth.
*   **Intranatal (Intrapartum) Infection:**
    *   Acquired during passage through an infected genital tract.
    *   Results from the aspiration of infected liquor or meconium following early rupture of membranes or repeated internal examinations.
    *   The infant becomes colonized in the perinatal period. Primary sites of colonization include the skin, [[nasopharynx]], [[oropharynx]], conjunctiva, and the umbilical cord.
*   **Postnatal (Nosocomial) Infection:**
    *   Transmission occurs through human contact (infected mother, relatives, or nursery staff).
    *   Cross-infection from an infected baby in the nursery.
    *   Infection acquired through feeding, bathing, clothing, or airborne routes.
    *   Infection associated with the environment of the neonatal intensive care unit (NICU) or the use of invasive monitoring devices.

> [!warning] Diagram Alert
> flowchart showing the routes of transmission for neonatal sepsis including antenatal, intranatal, and postnatal pathways

#### Common Pathogens
The microbial etiology of neonatal sepsis is diverse, often involving organisms that colonize the maternal genital tract or the hospital environment.
*   **Group B Streptococcus (GBS)**
*   **[[Staphylococcus aureus]]**
*   **[[Escherichia coli]] (E. coli)**
*   **[[Klebsiella]]**
*   **[[Pseudomonas Aeruginosa|Pseudomonas]]**
*   **Anaerobes**
*   **Fungi**, specifically **[[Candida albicans]]** (often causes oral thrush).

> **Mnemonic to remember common neonatal sepsis pathogens:**
> **"GECKOS"**
> **G** - Group B Streptococcus (GBS)
> **E** - Escherichia coli
> **C** - Candida
> **K** - Klebsiella
> **O** - Other anaerobes
> **S** - Staphylococcus aureus / Pseudomonas

#### Clinical Presentation
Neonatal infections can be difficult to diagnose because neonates often fail to express classic clinical signs. 

**Early Onset Neonatal Sepsis:**
*   **Timing:** The onset is abrupt, with 90% of infants becoming symptomatic by 24 hours of age.
*   **General Signs:** 
    *   Lethargy, jitteriness, and poor feeding/sucking.
    *   Instead of fever, the physiological response to sepsis in a neonate is often **[[hypothermia]]**.
*   **Cardiorespiratory Signs:** 
    *   Tachypnea, grunting, and signs of [[respiratory distress syndrome]] (RDS).
    *   Hypotension and poor tissue perfusion.
*   **Gastrointestinal Signs:** 
    *   Vomiting and abdominal distension.
*   **Severe/Less Common Presentations:** 
    *   Disseminated intravascular coagulation (DIC).
    *   [[Acute Bacterial Meningitis|Meningitis]].
    *   Persistent pulmonary hypertension of the newborn (PPHN).

#### Common Sites of Infection
Infections can range from localized to severe systemic involvement.

| **Category** | **Specific Sites and Conditions** |
| :--- | :--- |
| **Trivial but Potentially Serious** | 1. **Eyes**: [[Ophthalmia neonatorum]] (infection of the conjunctiva) <br> 2. **Skin**: Localized lesions/cellulitis <br> 3. **Umbilicus**: Omphalitis <br> 4. **Oral Cavity**: Oral thrush (usually due to *Candida albicans*) |
| **Severe Systemic** | 1. **Respiratory tract** (Pneumonia) <br> 2. **[[Sepsis\|Septicemia]]** (Bloodstream infection) <br> 3. **Meningitis** (CNS involvement) <br> 4. **Intra-abdominal infection** |

#### Laboratory Findings
Routine laboratory studies can show characteristic shifts indicating severe infection:
*   **Complete blood count (CBC):** Total leukocyte count (WBC count) is typically decreased (leukopenia).
*   **Differential Count:** Neutrophil count is characteristically depressed (neutropenia). 
*   **Hemogram Analysis:** A decreased WBC and decreased neutrophils highly suggest a diagnosis of sepsis when coupled with clinical symptoms.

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
