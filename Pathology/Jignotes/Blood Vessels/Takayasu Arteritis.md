---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 369
---

# Takayasu Arteritis

**Synonyms:** Pulseless disease, Aortic arch syndrome.

#### Definition
Takayasu arteritis is a form of granulomatous vasculitis that typically involves the medium and large sized arteries, chiefly affecting the aorta and its major branches. 

#### Epidemiology
*   **Age:** Typically presents in individuals **< 40 years of age**.
*   **Gender:** It chiefly affects young women.

#### Etiopathogenesis
*   The exact etiology of Takayasu arteritis is unknown.
*   It is strongly suspected to be caused by an autoimmune reaction directed against aortic tissue.

#### Clinical Features
The clinical presentation is largely driven by the ischemic effects resulting from the thrombotic occlusion and narrowing of the involved vessels:
*   **Vascular Signs:** 
    *   Classical **absence of pulse** in both arms, which gives it the name pulseless disease.
    *   Noticeable **pulse difference** between the upper and lower limbs.
*   **Organ Ischemia:**
    *   **Eye:** Prominent [[Phakomatoses#Ocular Manifestations|ocular manifestations]].
    *   **Heart:** Ischemia can lead to [[Myocardial Infarction)\|myocardial infarction]] and [[Heart failure|congestive heart failure]].
    *   **Brain:** Decreased perfusion leads to various neurologic deficits.

#### Morphology
Pathological examination of the affected vessels reveals distinct gross and microscopic changes:

*   **Gross Pathology:** 
    *   The aortic wall becomes irregularly thickened. 
    *   The intima appears markedly wrinkled.
*   **Microscopy:** 
    *   Characterized by severe transmural granulomatous inflammation.
    *   Presence of characteristic giant cells.
    *   Areas of patchy [[Tissue Necrosis|necrosis]] are seen specifically within the tunica media.

> [!warning] Diagram Alert
> Gross and microscopic appearance of Takayasu arteritis showing a thickened, wrinkled aortic wall and histology demonstrating transmural granulomatous inflammation with giant cells in the tunica media

#### Summary of Key Features

| Feature | Characteristic Description |
| :--- | :--- |
| **Vessels Involved** | Aorta and major branches (large and medium sized arteries) |
| **Target Demographics** | Females, < 40 years |
| **Key Histopathology** | Transmural granulomatous inflammation, giant cells, patchy necrosis |
| **Clinical Hallmark** | Loss of pulse in upper extremities, pulse difference |

#### Mnemonic
To easily remember the core features of Takayasu Arteritis, use the mnemonic **TAKAYASU**:
*   **T** - **Transmural granulomatous inflammation** 
*   **A** - **Aortic arch syndrome** (Aorta and its major branches)
*   **K** - **K**nown as **pulseless disease**
*   **A** - **Autoimmune reaction** suspected
*   **Y** - **Young women** (<40 years)
*   **A** - **A**bsent pulses in upper extremities
*   **S** - **S**evere ischemia (causes myocardial infarction, neurologic deficits)
*   **U** - **U**nequal pulses (upper vs. lower limbs)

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
