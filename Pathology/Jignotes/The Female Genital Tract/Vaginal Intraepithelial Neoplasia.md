---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 793
---

# Vaginal Intraepithelial Neoplasia

### **Vaginal Intraepithelial Neoplasia (VAIN)**

**Definition and Overview**
*   Vaginal intraepithelial neoplasia (VAIN) represents the pre-malignant squamous cell dysplasia of the vaginal mucosa. 
*   It serves as a direct precursor lesion to invasive carcinoma of the vagina, which is predominantly [[squamous cell carcinoma]].
*   *Epidemiology:* Primary carcinoma of the vagina and its precursor, vaginal intraepithelial neoplasia, are relatively uncommon tumours. They occur much less frequently when compared to their counterparts in the genital tract, namely [[cervical intraepithelial neoplasia]] (CIN) and [[vulval intraepithelial neoplasia]] (VIN). 

**Anatomical Context: The Vaginal Wall**
To understand the site of neoplasia, it is essential to review the normal structure of the [[vagina]], which is a collapsed cylinder extending from the vestibule to the cervix. The wall consists of 3 distinct layers:
1.  **Outer layer:** Composed of fibrous tissue.
2.  **Middle layer:** A muscular coat composed of a double layer of smooth muscle.
3.  **Inner layer:** An epithelial layer lined by stratified squamous epithelium. This epithelium normally undergoes cytologic variations in response to hormonal stimuli (e.g., oestrogen increases its thickness during reproductive years). VAIN specifically arises within this inner stratified squamous epithelium.

> **Mnemonic for Vaginal Wall Layers:**
> **F**ind **M**y **E**pithelium!
> **F**ibrous (Outer)
> **M**uscular (Middle)
> **E**pithelial (Inner)

**Aetiopathogenesis and the Role of HPV**
The pathogenesis of vaginal intraepithelial neoplasia is fundamentally linked to infections by the [[Human Papilloma Virus|Human papillomavirus]] (HPV), sharing an identical aetiological mechanism with cervical lesions. 
*   **Low-Risk HPV (Types 6, 11):** Implicated in producing koilocytic atypia, flat condyloma, and mild forms of squamous cell dysplasia.
*   **High-Risk HPV (Types 16, 18):** Implicated in driving progressive cellular atypia, loss of epithelial maturation, and severe dysplasia culminating in carcinoma in situ.

> [!warning] Diagram Alert
> Flowchart demonstrating the stepwise progression from normal vaginal stratified squamous epithelium to Vaginal Intraepithelial Neoplasia (VAIN) under the influence of high-risk HPV, ultimately breaching the basement membrane to become invasive squamous cell carcinoma.

**Detection and Cytopathology**
Because the vagina sheds superficial epithelial cells, VAIN can be effectively detected via non-invasive Pap smears. 

The cytopathological grading of these vaginal lesions utilizes the **Bethesda System** (TBS), which standardises the reporting for both cervical and vaginal cytopathology. The system classifies the degree of dysplasia into two primary tiers of squamous intraepithelial lesions (SIL) based on morphological features and the associated HPV types. 

### Classification of Vaginal Dysplasia (Bethesda System)

| Bethesda Category | Associated HPV Types | Cytomorphologic Features | Equivalent Dysplasia Grade |
| :--- | :--- | :--- | :--- |
| **Low-grade squamous intraepithelial lesion (L-SIL)** | HPV 6, 11 | Koilocytic atypia, formation of flat condyloma | Mild dysplasia |
| **High-grade squamous intraepithelial lesion (H-SIL)** | HPV 16, 18 | Progressive cellular atypia, marked loss of cellular maturation | Moderate dysplasia, Severe dysplasia, and carcinoma in situ |

*(Note: Data for the table is drawn directly from the Bethesda System classification criteria for cervico-vaginal lesions)*.

> **Mnemonic for HPV Risk and Progression:**
> **"Low is Slow, High will Grow"**
> *   **Low**-risk (6, 11) means **Slow** changes (L-SIL).
> *   **High**-risk (16, 18) means it will **Grow** aggressively (H-SIL & carcinoma in situ).

**Clinical Significance**
*   Early detection of vaginal intraepithelial neoplasia via Pap smears allows for therapeutic intervention before the neoplasm can breach the underlying basement membrane.
*   If left undetected or untreated, severe VAIN (represented as H-SIL or carcinoma in situ) possesses the malignant potential to evolve into invasive carcinoma of the vagina.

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
