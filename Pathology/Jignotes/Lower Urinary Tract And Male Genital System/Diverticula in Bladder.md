---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 734
---

# Diverticula in Bladder

*Disclaimer: Detailed pathology of bladder diverticula is not explicitly covered in the provided sources beyond its association as a complication of Benign Prostatic Hyperplasia. The following comprehensive notes incorporate standard medical pathology knowledge which you may want to independently verify.*

### **Bladder Diverticula**

#### **Definition**
A bladder diverticulum is a pouch-like eversion or outpouching of the bladder wall. It essentially consists of a herniation of the bladder mucosa through structural defects in the detrusor muscle.

> [!warning] Diagram Alert
> Illustration showing a normal bladder alongside a bladder with trabeculations and an outpouching diverticulum communicating through a narrow neck

#### **Classification**
Based on their origin and anatomical layers, they are classified into two main types:

| Feature | Congenital Diverticula | Acquired Diverticula |
| :--- | :--- | :--- |
| **Incidence** | Rare | Most common |
| **Aetiology** | Focal developmental defect in bladder musculature | Secondary to lower urinary tract obstruction |
| **Wall Composition** | Contains all layers of the normal bladder wall (True diverticulum) | Lacks a well-defined muscularis propria layer (False diverticulum) |
| **Number** | Usually solitary | Often multiple |

#### **Aetiopathogenesis**

**1. Acquired Diverticula (Secondary)**
*   Almost exclusively caused by **lower urinary tract obstruction** which forces the bladder to contract against high resistance, leading to elevated intravesical pressure.
*   **Common Underlying Causes:**
    *   **[[Benign Prostatic Hyperplasia]] (BPH):** The most frequent cause in older adult males. The enlarged [[prostate gland]] compresses the prostatic urethra.
    *   Urethral stricture
    *   Bladder neck contracture
*   **Pathogenesis Sequence:**
    1. Chronic obstruction leads to an increased force required to expel urine.
    2. The bladder responds via compensatory **[[hypertrophy]]** of the smooth muscle bundles (detrusor).
    3. This hypertrophy creates prominent, interwoven muscular ridges on the inner mucosal surface, a condition known as **trabeculation**.
    4. The continuously elevated intravesical pressure eventually forces the bladder mucosa and submucosa to herniate outward through the weaker points between these hypertrophied muscle bundles, creating a false diverticulum.

**2. Congenital Diverticula (Primary)**
*   Result from an embryological defect leading to localized weakness or failure of development of the detrusor muscle.
*   Often located near the ureteral orifices (specifically known as a Hutch diverticulum).

#### **Morphology**

*   **Gross Appearance:**
    *   They appear as pouch-like cystic structures protruding from the external surface of the bladder.
    *   They communicate with the main bladder lumen via a defined, often narrow neck.
    *   They can vary in size from less than 1 cm to massive pouches that occasionally exceed the size of the bladder itself.
*   **Microscopic Appearance:**
    *   The wall of an acquired diverticulum is composed only of an inner layer of urothelium (transitional epithelium) and an underlying layer of lamina propria (fibrovascular connective tissue).
    *   Characteristically, it has an **attenuated or completely absent muscularis propria** (muscle layer).
    *   The mucosal lining frequently shows features of [[chronic inflammation]] or squamous metaplasia due to chronic irritation from stagnant urine.

#### **Clinical Features and Complications**

Because acquired diverticula lack a proper muscle layer, they cannot contract adequately to empty themselves during micturition. This transforms them into reservoirs of **urinary stasis**, initiating a cascade of clinical issues:

*   **Urinary Tract Infection (UTI):** Stagnant urine acts as an excellent culture medium for bacteria, leading to chronic and recurrent infections.
*   **Bladder Calculi (Stones):** Urinary stasis and recurrent infections (especially with urea-splitting bacteria) strongly predispose the patient to the precipitation of urinary salts, forming stones exclusively within the pouch.
*   **Vesicoureteral Reflux (VUR):** If the diverticulum expands near the ureteral orifice, it can distort the normal anti-reflux valve mechanism, causing urine to flow backwards into the [[ureter]] and [[kidney]], which can trigger [[chronic pyelonephritis]].
*   **Neoplastic Transformation:** Chronic inflammation and prolonged exposure to urinary carcinogens due to stasis significantly increase the risk of developing **urothelial carcinoma** or **[[squamous cell carcinoma]]** within the diverticular lining. Tumours arising here carry a poor prognosis because the absent muscle layer allows early invasion into extravesical perivesical tissues.

**Mnemonic for Complications of Bladder Diverticula:**
**STORM**
*   **S**tones (urinary calculi)
*   **T**umours (urothelial carcinoma / squamous cell carcinoma)
*   **O**bstruction (massive diverticula can rarely compress adjacent pelvic structures)
*   **R**eflux (vesicoureteral reflux)
*   **M**icrobial infections (recurrent [[Treatment of Urinary Tract Infections|urinary tract infections]])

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
