---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 773
---

# Inflammation of Prostate

# [[Prostatitis]] (Inflammation of the [[Prostate Gland]])

Prostatitis refers to the inflammatory involvement of the prostate gland. It is a common condition that can be broadly classified into acute, chronic, and granulomatous types. 

### 1. Acute Prostatitis

**Etiology and Pathogenesis**
*   **Routes of Infection:** Acute prostatitis most commonly occurs due to the ascent of bacteria from the [[urethra]], descent from the upper [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]] or [[urinary bladder]], or occasionally via lymphogenous or hematogenous spread from a distant focus of infection.
*   **Predisposing Factors:** The infection may occur spontaneously or act as a complication of urethral manipulation, such as catheterization, cystoscopy, urethral dilatation, and other surgical procedures on the prostate.
*   **Causative Organisms:**
    *   *Young Adults:* Most commonly caused by sexually transmitted pathogens, specifically *[[Chlamydia trachomatis]]* and *[[Neisseria gonorrhoeae]]*.
    *   *Older Adults:* Common pathogens are those responsible for typical [[Treatment of Urinary Tract Infections|urinary tract infections]], chiefly *[[Escherichia coli]]*. Other implicated organisms include *[[Klebsiella]]*, *Proteus*, *[[Pseudomonas Aeruginosa|Pseudomonas]]*, *Enterobacter*, gonococci, staphylococci, and streptococci.

> **Mnemonic for Acute Prostatitis Pathogens in Older Men:** **"PECK"**
> *   **P** - *Proteus* / *Pseudomonas*
> *   **E** - *Escherichia coli* / *Enterobacter*
> *   **C** - Cocci (staphylococci, streptococci, gonococci)
> *   **K** - *Klebsiella*

**Clinical Features**
*   Patients typically present with dysuria accompanied by fever and chills.
*   On digital rectal examination (DRE), the prostate gland is characteristically tender and boggy.
*   Laboratory evaluation of prostatic secretions reveals numerous white blood cells (WBCs), and urine culture is positive for the causative bacteria.

**Morphology**
*   **Gross Appearance:** The prostate gland is enlarged, swollen, and tense. The cut section reveals multiple [[abscesses]] and distinct foci of [[Tissue Necrosis|necrosis]].
*   **Microscopic Appearance:** The prostatic acini are markedly dilated and engorged with a thick neutrophilic exudate. The surrounding prostatic stroma displays a diffuse acute inflammatory infiltrate, accompanied by [[edema]], [[hyperemia]], and focal necrosis.

> [!warning] Diagram Alert
> Microscopic appearance of acute prostatitis showing prostatic acini filled with neutrophilic exudate, surrounded by severe stromal edema and inflammatory cells

---

### 2. Chronic Prostatitis

**Etiology and Pathogenesis**
*   Chronic prostatitis is a much more common entity, with foci of [[chronic inflammation]] frequently observed in the prostate glands of men over 40 years of age.
*   It can be categorized into chronic bacterial and chronic abacterial forms (the latter is often referred to as chronic pelvic pain syndrome).

**Clinical Features**
*   The condition is usually asymptomatic and found incidentally.
*   When symptomatic, patients typically present with dysuria associated with deep pelvic pain or low back pain.
*   It may occasionally manifest with systemic or allergic-type reactions, such as iritis, neuritis, or [[arthritis]].
*   Analysis of prostatic secretions will show increased WBCs; however, in abacterial cases, bacterial cultures remain negative.

---

### 3. Granulomatous Prostatitis
A specific histological variant characterized by a granulomatous inflammatory response within the prostatic stroma. It can be infectious (e.g., following BCG treatment for bladder cancer, fungal) or non-infectious (e.g., secondary to ruptured prostatic ducts leaking secretions into the stroma).

---

### Summary Table: Acute vs. Chronic Prostatitis

| Feature | Acute Prostatitis | Chronic Prostatitis |
| :--- | :--- | :--- |
| **Onset** | Sudden and severe | Insidious, long-standing |
| **Common Pathogens** | *[[E. coli]]*, *[[Chlamydia Trachomatis\|Chlamydia]]*, *Neisseria gonorrhoeae* | Bacterial or Abacterial |
| **Clinical Presentation** | Fever, chills, dysuria | Often asymptomatic, pelvic pain, low back pain |
| **Digital Rectal Exam** | Tender, boggy prostate | Non-specific, may be mildly tender |
| **Secretions & Culture** | WBCs present, Culture POSITIVE | WBCs present, Culture NEGATIVE (in abacterial forms) |
| **Histopathology** | Neutrophilic exudate in prostatic acini, stromal edema, abscesses | Foci of chronic inflammation (lymphocytes, macrophages) |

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
