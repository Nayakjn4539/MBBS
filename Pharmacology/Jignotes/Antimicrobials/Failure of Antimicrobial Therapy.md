---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 915
---

# Failure of Antimicrobial Therapy

### Causes of Antimicrobial Failure

Failure of antimicrobial therapy is a critical clinical challenge that occurs when an infection does not resolve despite the administration of antibiotics. The reasons for failure can be broadly classified into drug, host, site, and organism-related factors.

#### 1. Improper Selection and Administration
*   **Wrong Parameters:** Improper selection of the antimicrobial agent, inadequate dose, incorrect route of administration, or inappropriate duration of treatment.
*   **Wrong Diagnosis:** Attempting to treat untreatable infections, such as viral infections, or other non-infectious causes of fever like malignancy and collagen diseases. 
*   **Late Initiation:** Treatment begun too late can lead to overwhelming infection and irreversible tissue damage.

#### 2. Host-Related Factors
*   **Poor Host Defence:** Conditions such as leukaemia, [[neutropenia]], [[AIDS]], or the use of immunosuppressant drugs severely impair the host's immune system. This is particularly problematic if a bacteriostatic AMA (antimicrobial agent) is used instead of a bactericidal AMA, because bacteriostatic drugs rely heavily on the host's immune cells to ultimately clear the infection.

#### 3. Failure to Take Adjuvant Measures
Antibiotics alone are often insufficient for complete cure if anatomical or structural issues are not addressed. Failure frequently occurs when necessary medical or surgical interventions are skipped:
*   Lack of surgical drainage of a pus cavity or abscess.
*   Failure to remove a foreign body, infected implant, or prosthesis.
*   Failure to relieve a mechanical obstruction (e.g., biliary obstruction or urinary tract obstruction).

#### 4. Anatomical and Local Penetration Barriers
Adequate levels of an antibiotic must reach the site of infection. Natural or pathological barriers can severely limit drug delivery:
*   **Anatomical Barriers:** The infecting organism may be sequestered behind physical barriers where drug penetration is severely restricted, such as:
    *   Vegetations on heart valves in subacute bacterial endocarditis (SABE).
    *   Inside the eyeball.
    *   Across the Blood-Brain Barrier (Blood-Brain Barrier).
*   **Adverse Local Tissue Factors:** Conditions prevailing at the site of infection can neutralize or impair the action of antimicrobial agents:
    *   **Pus and secretions:** Accumulation decreases the efficacy of drugs like [[sulfonamides]] and [[aminoglycosides]].
    *   **Haematomas:** Drugs like [[tetracyclines]], [[penicillins]], and cephalosporins bind to degraded haemoglobin within a [[haematoma]], reducing their free, active concentration.
    *   **Acidic environment:** Lowering of pH at the inflamed infection site markedly reduces the activity of macrolide antibiotics and aminoglycosides.
    *   **Anaerobic environment:** The lack of oxygen in the center of an abscess impairs the active bacterial transport processes required to concentrate aminoglycosides inside the bacterial cell.

#### 5. Pathogen-Related Factors
*   **Dormant Organisms:** The presence of dormant or altered organisms, known as persisters, that are metabolically inactive. Since many antibiotics (like beta-lactam antibiotics) act primarily on actively multiplying bacteria, these persisters survive the initial therapy and later give rise to an infection relapse.
*   **Biofilms:** Bacteria adhering to foreign surfaces or necrotic tissues secrete an exopolymer matrix to create a biofilm. The exopolysaccharide matrix binds the drugs and restricts target access, rendering the bacteria highly resilient to eradication.
*   **Antimicrobial Resistance:** Innate or acquired [[drug resistance]] resulting from genetic mutations, enzymatic degradation (e.g., beta-lactamases), or active efflux pumps.

> [!warning] Diagram Alert
> Flowchart illustrating the interplay of pharmacological, host, and microbiological factors leading to the failure of antimicrobial therapy

### Mnemonic for Causes of Antimicrobial Failure
To easily remember the reasons for antimicrobial failure, think of the word **FAILURE**:
*   **F** - **[[Trauma to external ear#Foreign Bodies|Foreign bodies]]** & local **F**actors (pus, acidic pH, hematomas)
*   **A** - **Adjuvant measures** neglected (no drainage of abscess)
*   **I** - **Improper drug selection** (wrong dose/route) or **Immunocompromised host**
*   **L** - **Late initiation** of therapy
*   **U** - **Untreatable conditions** (viral infections, malignancy)
*   **R** - **Resistance** & restricted penetration (blood-brain barrier, SABE vegetations)
*   **E** - **Elusive organisms** (dormant bacteria/persisters and biofilms)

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
---
