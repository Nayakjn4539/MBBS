---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 566
---

# Infectious mononucleosis

### Etiology and Transmission
Infectious mononucleosis (IM), often referred to as the "kissing disease" or "glandular disease," is an acute viral syndrome primarily caused by the [[Epstein-Barr virus]] (EBV), also known as Human herpesvirus-4 (HHV-4). 

*   **Primary Agent:** Epstein-Barr virus (EBV)
*   **Alternative Agents:** [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (Cytomegalovirus) accounts for 8% to 20-50% of mononucleosis-like cases. Other rare agents include Human herpesvirus-6 (HHV-6), [[Toxoplasma gondii]], and [[Human immunodeficiency virus]] ([[HIV  AIDS|HIV]]).
*   **Transmission:** Intimate and prolonged oral contact with saliva (e.g., kissing). It can also be transmitted via [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] and [[Bone Marrow Examination and Biopsy|bone marrow transplantation]]. 
*   **Source:** Asymptomatic seropositive individuals chronically shed the virus in oropharyngeal secretions.

### Pathogenesis
The pathogenesis of infectious mononucleosis involves a complex interaction between the virus and the host's immune system:

1.  **Viral Entry & Attachment:** EBV initially infects the pharyngeal epithelial cells and [[B lymphocytes]] in the [[oropharynx]].
2.  **Receptor Binding:** The virus attaches to the CD21 receptor (also known as complement receptor CR2) on the surface of B lymphocytes.
3.  **Immortalization:** EBV does not actively replicate inside the B lymphocytes to cause cell lysis. Instead, it establishes a latent infection, immortalizing the B lymphocytes and enabling them to proliferate indefinitely in culture.
4.  **Immune Response:** The host mounts a vigorous cellular immune response. Cytotoxic T lymphocytes (CD8 T cells) become activated against the EBV-infected B lymphocytes. 
5.  **Atypical Lymphocytosis:** These highly activated CD8 T cells appear in the peripheral blood as characteristic atypical lymphocytes.

> [!warning] Diagram Alert
> Flowchart showing EBV transmission via saliva -> infection of pharyngeal epithelial cells -> binding to CD21 on B cells -> T-cell activation leading to the appearance of atypical lymphocytes and glandular enlargement

### Clinical Manifestations
The incubation period for infectious mononucleosis ranges from 4 to 7 weeks. The onset is typically gradual. 

**Classic Symptoms:**
*   **Fever**, myalgia, headache, and severe malaise.
*   **Exudative pharyngitis** (severe sore throat with tonsillar exudates).
*   **Cervical lymphadenopathy** (swollen lymph nodes, particularly in the posterior cervical chain).
*   **Hepatosplenomegaly** (enlargement of the liver and spleen).
*   **Antibiotic-induced Rash:** A generalized maculopapular rash classically develops if the patient is erroneously treated with [[ampicillin]] or [[amoxicillin]].

> **Mnemonic for Infectious Mononucleosis:**
> **F-L-A-S-H**
> **F**ever
> **L**ymphadenopathy (cervical)
> **A**typical lymphocytes & **A**mpicillin rash
> **S**plenomegaly / Sore throat (exudative pharyngitis)
> **H**eterophile antibodies

### Laboratory Diagnosis
Diagnosis is based on the combination of clinical presentation, hematological findings, and serological tests.

#### 1. Hematology
*   **Atypical lymphocytosis**: Elevated mononuclear cell count with a high percentage of atypical lymphocytes (activated CD8 T cells).
*   Elevated liver enzymes (due to mild, secondary hepatitis).

#### 2. Serology: Nonspecific Heterophile Antibody Tests
EBV induces the production of heterophile antibodies—antibodies that non-specifically cross-react with antigens of other species (e.g., sheep and horse red blood cells).
*   **Paul-Bunnell test**: Demonstrates heterophile antibodies that agglutinate sheep erythrocytes.
*   **Differential absorption test**: Distinguishes IM antibodies from naturally occurring Forssman antibodies or serum sickness antibodies. IM antibodies are absorbed by ox red cells but *not* absorbed by guinea pig kidney cells.
*   **Monospot test**: A rapid latex agglutination test detecting the same heterophile antibodies.

#### 3. Serology: Specific EBV Antibodies
Used when heterophile tests are negative or for staging the disease (using [[Enzyme-Linked Immunosorbent Assay|ELISA]] or indirect immunofluorescence assay).
*   **Anti-VCA (Antibody to viral capsid antigen)**: IgM indicates acute infection; IgG indicates past or chronic infection.
*   **Anti-EA (Antibody to early antigen)**: Present in acute infection.
*   **Anti-EBNA (Antibody to EBV nuclear antigen)**: Appears late in convalescence and persists for life.

#### 4. Molecular Methods
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR)**: Detection of EBV DNA or EBER RNA is highly sensitive and specific, widely used to monitor viral load, especially in immunocompromised patients.

> [!warning] Diagram Alert
> Microscopic image or illustration showing an atypical lymphocyte with a large, irregular nucleus and abundant, vacuolated cytoplasm skirting around adjacent red blood cells

### Differentiating EBV from CMV Mononucleosis

| Feature | Epstein-Barr virus (EBV) | Cytomegalovirus (CMV) |
| :--- | :--- | :--- |
| **Syndrome Name** | Infectious mononucleosis | Mononucleosis-like syndrome |
| **Exudative pharyngitis** | Prominent | Absent |
| **Cervical lymphadenopathy** | Prominent | Absent / Minimal |
| **Heterophile antibodies** | Positive (Elevated) | Negative |
| **Atypical lymphocytosis** | Seen | Seen |
| **Specific Serology** | Antibodies to viral capsid antigen | Antibodies to CMV |

### Treatment and Prevention
*   **Supportive Care:** The disease is generally self-limiting. Treatment is symptomatic, focusing on rest and [[Teratology and prescribing in pregnancy#Analgesics|analgesics]].
*   **Avoid Specific Antibiotics:** Avoid ampicillin and amoxicillin to prevent the characteristic severe rash. 
*   **Antiviral Therapy:** [[Acyclovir]] is *not* clinically effective for infectious mononucleosis. While it reduces viral shedding, it has no effect on immortalized B lymphocytes. 
*   **Prevention:** No vaccine is currently available. Strict isolation of patients is not necessary as casual temporary contact does not efficiently transmit the infection.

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
