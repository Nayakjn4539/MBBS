---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 489
---

# Q fever

### Etiology and Transmission
**Q fever** is a zoonotic disease caused by the obligate intracellular bacterium **[[Coxiella burnetii]]**.
*   **Transmission**: Human infection primarily occurs via **inhalation** of infected dust (e.g., from barnyards or slaughterhouses). It can also be transmitted via ingestion of contaminated milk or by **soft ticks**.
*   **Resistance**: The organism is highly resistant to heat, drying, and host degradative enzymes.

> [!warning] Diagram Alert
> Flowchart demonstrating the transmission cycle of Coxiella burnetii from animal reservoirs to humans via inhalation, and subsequent dissemination to the cardiovascular system

### Cardiovascular Pathogenesis
Once inhaled, **Coxiella burnetii** infects **[[macrophages]]** and disseminates. Its cardiovascular tropism and pathogenesis are characterized by:
*   **Phagolysosome survival**: It escapes intracellular killing by inhibiting the final phagosome maturation step and resisting the acidic environment by producing **[[superoxide dismutase]]**.
*   **Autoimmune mechanism**: The infection induces **autoantibodies** specifically directed against **cardiac muscles** and **smooth muscles**. 

### Cardiovascular Manifestations
The cardiovascular system (CVS) is severely affected in both the acute and chronic phases of the disease. 

#### 1. Acute Q Fever
Presents after an incubation period of 3 to 30 days.
*   **CVS Features**: **[[Myocarditis]]** and **[[Pericarditis]]**.
*   *Other systemic features*: **Hepatitis**, **interstitial pneumonia**, and central nervous system involvement.

#### 2. Chronic Q Fever
Occurs after a latency period of months to years (2–3 years).
*   **CVS Features**: The hallmark is **[[Infective Endocarditis|Endocarditis]]**. 
*   It is a classic and major cause of **culture-negative endocarditis**.
*   **Risk Factors**: It almost exclusively occurs in patients with underlying **[[valvular heart disease]]** or underlying **[[immunosuppression]]**.

### Antigenic Phase Variation
**Coxiella burnetii** exhibits **phase variation** in its **lipopolysaccharide** (LPS) surface antigens, which is critical for diagnosing the stage of CVS involvement.

| Disease Stage | Dominant Antibody Response | Clinical CVS Correlation |
| :--- | :--- | :--- |
| **Acute Q Fever** | Antibodies to **Phase II antigens** | **Myocarditis**, **Pericarditis** |
| **Chronic Q Fever** | Antibodies to **Phase I antigens** | **Culture-negative endocarditis** |

> **Mnemonic for Q Fever Phase Antigens:**
> **"Acute is II, Chronic is I"** 
> *(Acute disease has a short word length = Phase II; Chronic disease has a long word length = Phase I).*

### Laboratory Diagnosis
Due to the fastidious and highly infectious nature of the organism, routine culture is not recommended.
*   **Serology (Method of choice)**: **Indirect immunofluorescence assay** (IFA) is highly sensitive and specific. It detects the phase-specific **IgM antibodies** and **IgG antibodies**.
*   **Molecular Methods**: **[[Molecular Diagnostics|Polymerase chain reaction]]** (PCR) targeting the **citrate synthase gene** or **heat-shock protein gene**.
*   **Isolation**: Can be isolated from **[[blood]]** or **cardiac valve tissue** via intraperitoneal inoculation into animals (hamsters, guinea pigs) or **cell culture** (human embryonic lung fibroblasts).

### Treatment and Prevention
Treatment strategies depend heavily on whether the patient has acute myocarditis or chronic endocarditis.

*   **Chronic Q Fever / Endocarditis**: Requires prolonged therapy. The regimen of choice is **[[Doxycycline]]** combined with **Hydroxychloroquine**. 
    *   *Mechanism*: **Hydroxychloroquine** alkalinizes the acidic **phagolysosome**, which renders the **Doxycycline** bactericidal against the intracellular organisms.
*   **Prevention**: 
    *   **Vaccination**: An **inactivated whole-cell vaccine** (Q-Vax) is available for occupationally exposed workers.
    *   **Pasteurization**: The organism survives standard **Holder's method**; therefore, milk must be pasteurized using the **Flash method** to kill the pathogen.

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
