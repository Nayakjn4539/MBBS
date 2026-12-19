---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 567
---

# Adenovirus Infections

### Virology and Structure

**[[Adenovirus]]** belongs to the family **Adenoviridae**. It is a common cause of both upper and lower respiratory tract infections, alongside various other systemic manifestations.

*   **Genome:** Double-stranded linear DNA.
*   **Capsid:** Icosahedral symmetry.
*   **Envelope:** It is a nonenveloped virus (naked virus).
*   **Morphology:** Exhibits a "satellite-shaped" appearance due to spike-like structures (long antenna-like projections) that function as hemagglutinin receptors.
*   **Serotypes:** There are over 50 recognized serotypes of human adenoviruses.

> [!warning] Diagram Alert
> Schematic representation of an Adenovirus virion showing its nonenveloped icosahedral capsid and the characteristic protruding glycoprotein spikes/fibers acting as hemagglutinin receptors

### Pathogenesis and Tissue Tropism

*   **Target Cells:** Adenoviruses efficiently infect and replicate in the [[Simple diffusion|epithelial cells]] of the respiratory tract, eye, [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and [[urinary bladder]].
*   **Mechanism of Injury:** The productive viral replication cycle directly kills the host cell (cytocidal effect), leading to tissue damage and symptom onset.
*   **Systemic Spread:** While mostly causing localized illnesses, disseminated infections can occur in immunocompromised patients, frequently leading to fatal outcomes.

### Clinical Manifestations

Although focusing on the respiratory system, Adenovirus causes a diverse array of clinical syndromes affecting multiple organ systems. 

**Mnemonic** to remember the major clinical presentations: 
Think of "**A DEN** of viruses"
*   **A** - Acute respiratory disease & [[Atypical pneumonia]]
*   **D** - [[Acute Diarrhoeal Diseases|Diarrhea]] (Infantile gastroenteritis)
*   **E** - Epidemic keratoconjunctivitis & Eye infections
*   **N** - Nephropathy / Hemorrhagic cystitis

#### 1. Respiratory Infections
*   **Upper Respiratory Tract Infections (URTI):** A leading cause of the common cold and rhinitis. It also frequently presents as acute febrile pharyngitis.
*   **Pharyngoconjunctival fever:** Characterized by the concurrent presentation of pharyngitis and [[conjunctivitis]].
*   **Acute respiratory disease (ARD):** Most commonly associated with outbreaks in military recruits. 
*   **Lower Respiratory Tract Infections:** Causes viral pneumonia (an atypical pneumonia). In patients with [[Acquired Immunodeficiency Syndrome|immunodeficiency]] (e.g., [[AIDS]]), it carries a much higher risk of progressing to severe, fatal [[pneumonia]].

#### 2. Ocular Infections
*   **[[Follicular conjunctivitis]]:** A common, self-limiting eye infection.
*   **Epidemic keratoconjunctivitis (EKC):** A highly contagious and severe infection, classically caused by serotypes 8, 19, and 37.

#### 3. Gastrointestinal Infections
*   **Infantile gastroenteritis:** Typically caused by serotypes 40 and 41.

#### 4. Urinary Tract and Other Infections
*   **Acute hemorrhagic cystitis:** An acute, self-limiting infection occurring primarily in young boys, characterized by [[hematuria]] where the virus can be recovered from the urine.
*   **Cardiac dysfunction:** Recognized as a cause of left ventricular dysfunction (myocarditis) in both children and adults.

### Laboratory Diagnosis

| Diagnostic Modality | Key Findings / Clinical Value |
| :--- | :--- |
| **Viral Culture** | Isolated on cell lines; typical cytopathic effect (CPE) presents as **granular clumping** and rounding of swollen cells. |
| **Direct Antigen Detection** | [[Enzyme-linked immunosorbent assay]] ([[Enzyme-Linked Immunosorbent Assay\|ELISA]]) is commonly used directly on stool specimens for the rapid diagnosis of adenoviral gastroenteritis. |
| **Serology** | Identification of specific serotypes can be achieved via [[Neutralization Tests#Neutralization Test\|neutralization test]] or hemagglutination inhibition test using type-specific antisera. |
| **Molecular Methods** | [[Molecular Diagnostics\|Polymerase chain reaction]] ([[PCR]]) can rapidly amplify and detect viral DNA. |

### Treatment and Prevention

*   **Treatment:** Therapy is entirely supportive as there are currently no specific antiviral agents approved or effective for the treatment of adenovirus infections.
*   **Prevention:** 
    *   Strict hygiene and handwashing (highly contagious via respiratory droplets, fecal-oral route, and fomites).
    *   **Vaccination:** A live unattenuated adenovirus vaccine containing Adenovirus type 4 and Adenovirus type 7 is available.
    *   **Administration:** It is uniquely formulated for **oral administration**.
    *   **Target Population:** It is specifically licensed and restricted for use in **military personnel** to prevent epidemics of acute respiratory disease.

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
