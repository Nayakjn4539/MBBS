---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 737
---

# Acute Cystitis

Acute cystitis is an acute inflammatory condition of the [[urinary bladder]], most commonly caused by an ascending bacterial infection. It is one of the most frequent manifestations of urinary tract infection (UTI). 

### Aetiology and Pathogenesis

The majority of cases arise due to an **ascending infection** through the [[urethra]]. Females have a significantly higher incidence of acute cystitis due to a shorter urethra and its proximity to the anal region. 

**Major Risk Factors:**
*   Sexual intercourse
*   Urinary stasis (e.g., due to obstruction or incomplete bladder emptying)
*   Placement of urinary catheters

**Common Pathogens:**
*   *[[Escherichia coli]]*: The most common pathogen, responsible for approximately 80% to 90% of cases. 
*   *Staphylococcus saprophyticus*: A frequent cause of urinary tract infection specifically in young, sexually active women.
*   *Klebsiella pneumoniae*
*   *Proteus mirabilis*
*   *Enterococcus faecalis*
*   *[[Pseudomonas aeruginosa]]* and *Enterobacter* (often seen in hospital-acquired or catheter-associated settings).

> **Mnemonic for UTI Pathogens: "SEEK PP"**
> *   **S**taphylococcus saprophyticus
> *   **E**scherichia coli (most common)
> *   **E**nterococcus faecalis
> *   **K**lebsiella pneumoniae
> *   **P**roteus mirabilis
> *   **P**seudomonas aeruginosa

### Clinical Features

The classical clinical presentation of acute cystitis is localized to the lower urinary tract:
*   **Dysuria** (pain or burning during urination)
*   **Urinary frequency** and **urinary urgency**
*   **Suprapubic pain** or lower abdominal discomfort
*   *Systemic signs* (e.g., high fever) are usually absent in simple, uncomplicated cystitis, which helps distinguish it from upper urinary tract infections like [[pyelonephritis]]. However, severe cases or cases with accompanying bacteraemia may manifest with systemic features such as fever, chills, and malaise.

### Laboratory Findings and Diagnosis

The diagnosis is primarily established through urine analysis and confirmed by a urine culture. 

| Diagnostic Modality | Characteristic Findings in Acute Cystitis |
| :--- | :--- |
| **Urinalysis (Microscopy)** | Demonstrates cloudy urine with > 10 WBCs per high power field (hpf). |
| **Urine Dipstick** | Positive **leukocyte esterase** (reflecting pyuria/neutrophil presence) and positive **nitrites** (produced when certain bacteria reduce urinary nitrates). |
| **Urine Culture** | Identifies the causative organism and directs targeted antibiotic therapy. |

**Important Clinical Concept: Sterile Pyuria**
Sterile pyuria is defined as the presence of pyuria (>10 WBCs/hpf and a positive leukocyte esterase) coupled with a negative routine urine culture. 
*   It strongly suggests [[urethritis]] caused by atypical organisms such as *[[Chlamydia trachomatis]]* or *[[Neisseria gonorrhoeae]]*.
*   The dominant presenting clinical sign for these infections is also dysuria.

### Morphology

> [!warning] Diagram Alert
> Gross and microscopic appearance of acute cystitis showing inflamed bladder mucosa with neutrophilic exudate and mucosal ulceration

**Gross Pathology:**
*   The bladder mucosa appears markedly red, swollen, and haemorrhagic.
*   A suppurative exudate (pus) or patchy mucosal ulcers may be visualized covering the lining of the urinary bladder.

**Microscopic Features:**
*   Characterized by an intense neutrophilic exudate infiltrating the mucosa and submucosa, often admixed with [[lymphocytes]] and [[macrophages]].
*   The tissue demonstrates prominent oedema and vascular congestion of the mucosa.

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
