---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 964
---
# Antibiotics for Typhoid Fever

### Antibiotics for Typhoid Fever (Enteric Fever)

[[Typhoid fever]], also known as [[enteric fever]], is a systemic infection primarily caused by the bacterium *Salmonella typhi*. The choice of antimicrobial agents has evolved significantly over the years due to the rapid emergence of multidrug-resistant strains (MDR-TB) and fluoroquinolone resistance. 

Currently, Beta-Lactam Antibiotics, specifically **third-generation cephalosporins**, form the cornerstone of empirical and definitive therapy. 

#### 1. Primary Beta-Lactam Antibiotics (Third-Generation Cephalosporins)
These are currently the fastest-acting and most reliable drugs for empirical therapy of typhoid fever, especially in children and in areas with high rates of resistance to older drugs.

*   **[[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] (Parenteral):**
    *   **Status:** Drug of choice for severe or complicated enteric fever.
    *   **Advantages:** Highly effective against multidrug-resistant Salmonella typhi strains (those resistant to [[chloramphenicol]], [[ampicillin]], and [[cotrimoxazole]]) and strains resistant to [[Fluroquinolones|fluoroquinolones]].
    *   **Dosage:** 
        *   *Adults:* 4 g i.v. daily for 2 days, followed by 2 g/day until 2 days after the fever subsides. 
        *   *Children:* 75–100 mg/kg once daily for 7–10 days.
*   **Cefoperazone (Parenteral):**
    *   **Status:** An excellent alternative to ceftriaxone for intravenous administration. Fast-acting and highly reliable.
*   **Cefixime (Oral):**
    *   **Status:** The oral drug of choice for uncomplicated, out-patient management of typhoid fever. 
    *   **Advantages:** Allows for step-down therapy once the patient's condition stabilizes on intravenous cephalosporins.

#### 2. Alternative Antibiotic Classes
When Beta-Lactam Antibiotics cannot be used (e.g., severe cephalosporin allergy) or based on specific susceptibility profiles, other classes are utilized.

*   **Fluoroquinolones (e.g., [[Ciprofloxacin]], [[Ofloxacin]]):**
    *   Historically the drugs of choice, but their empirical use is currently declining due to widespread resistance. 
    *   *Special Indication:* Ciprofloxacin remains highly effective for eradicating the typhoid carrier state. 
    *   *Caution:* Generally avoided as first-line empirical therapy in children.
*   **Macrolides (e.g., [[Azithromycin]]):**
    *   **Status:** A potent alternative for multidrug-resistant typhoid fever.
    *   **Advantages:** Specifically indicated for patients allergic to cephalosporins.

#### 3. Historical / Obsolete Drugs
The following drugs were traditionally the first-line treatment for typhoid fever but are now rarely used for empirical therapy due to high resistance rates among *Salmonella typhi* isolates:
*   **Chloramphenicol**
*   **Ampicillin**
*   **Cotrimoxazole** (Trimethoprim-Sulfamethoxazole)

---

### Comparison of Antibiotics in Typhoid Fever

| Drug Class | Specific Agents | Route | Clinical Role & Status |
| :--- | :--- | :--- | :--- |
| **Third-Generation Cephalosporins** | Ceftriaxone, Cefoperazone | IV | **1st Line (Severe):** Fastest acting, highly reliable for empirical and MDR cases. |
| **Third-Generation Cephalosporins** | Cefixime | Oral | **1st Line (Mild/Moderate):** Oral drug of choice for uncomplicated cases. |
| **Macrolides** | Azithromycin | Oral | **Alternative:** Used in MDR typhoid and for patients with cephalosporin allergy. |
| **Fluoroquinolones** | Ciprofloxacin | Oral / IV | **Targeted / Carrier State:** Use depends on susceptibility. Eradicates biliary carriers. |
| **Older Beta-Lactam Antibiotics / Others** | Ampicillin, Chloramphenicol | Oral / IV | **Obsolete Empirically:** High resistance limits use; requires proven susceptibility. |

---

> [!warning] Diagram Alert
> Algorithm for empirical treatment of Typhoid fever detailing the step-wise approach starting from suspected enteric fever to the choice between intravenous Ceftriaxone for severe cases versus oral Cefixime for uncomplicated cases, and alternatives like Azithromycin for cephalosporin-allergic patients.

### Mnemonic for Typhoid Fever Antibiotics
To remember the current and historical drugs used for Typhoid, remember **"C-FACT"**:
*   **C** - **Ceftriaxone** / **Cefixime** (Current Drugs of Choice)
*   **F** - **Fluoroquinolones** (For carriers, but high resistance)
*   **A** - **Azithromycin** (Alternative for allergy/MDR)
*   **C** - **Chloramphenicol** (Classic/Historical drug)
*   **T** - **Trimethoprim-Sulfamethoxazole** (Cotrimoxazole - Historical)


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
