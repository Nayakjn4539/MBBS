---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 757
---

# Non-Specific Epididymitis

**Definition and General Features**
* Inflammation of the testis is clinically termed as [[orchitis]], whereas inflammation of the epididymis is referred to as epididymitis. 
* In the male genital tract, epididymitis is significantly more common than isolated orchitis.
* Because these anatomical structures are in close proximity, the inflammatory process often spreads contiguously, leading to a combined infectious presentation known as [[epididymo-orchitis]].

*Note: While the core definitions are derived from the sources, certain specific etiological and histological details below are supplemented from standard medical pathology literature to ensure a comprehensive, exam-ready response.*

**Aetiopathogenesis**
Inflammation typically reaches the epididymis via a retrograde spread (ascending infection) from the [[urethra]], [[urinary bladder]], or [[prostate gland]].

| Patient Age Group | Common Causative Organisms | Associated Clinical Conditions |
| :--- | :--- | :--- |
| **Young Men (< 35 years)** | [[Chlamydia trachomatis]], [[Neisseria gonorrhoeae]] | Sexually transmitted infections, [[urethritis]], acute prostatitis |
| **Older Men (> 35 years) & Children** | [[Escherichia coli]], [[Pseudomonas Aeruginosa\|Pseudomonas]] | Urinary tract infections, anatomical abnormalities, or nodular hyperplasia of prostate causing urine stasis |

**Morphology**

> [!warning] Diagram Alert
> Flowchart depicting the histological progression from acute neutrophilic infiltration in the epididymis to chronic fibrosis, resulting in tubular obliteration and subsequent male infertility

* **Gross Pathology:**
  * The affected epididymis appears enlarged, indurated, and markedly hyperemic.
  * Cross-sectioning may reveal distinct, localized yellowish-white microabscesses or a diffuse purulent exudate.
  * The surrounding tunica vaginalis is often thickened, congested, and covered with a fibrinous or purulent exudate.

* **Microscopic Pathology:**
  * *Acute Stage:* The interstitial connective tissue of the epididymis displays marked [[edema]], vascular congestion, and a dense acute inflammatory infiltrate composed predominantly of [[Leukocyte Classification#Neutrophils|neutrophils]] (pus cells).
  * *Progression:* The neutrophils rapidly invade the walls and lumina of the epididymal tubules. This intense inflammatory response can cause liquefactive necrosis of the tubular epithelium and overt abscess formation.
  * *Chronic Stage:* If the acute infection is incompletely resolved, the infiltrate transitions to a mononuclear composition rich in [[lymphocytes]], plasma cells, and [[macrophages]]. Over time, this chronic inflammation leads to significant fibroblastic proliferation and extensive scarring.

**Complications**
1. **Epididymo-orchitis:** Direct extension of the suppurative inflammation from the epididymis into the adjacent testicular parenchyma.
2. **Abscess Formation:** Widespread tissue destruction leading to a localized collection of pus in the scrotum.
3. **Male Infertility:** Healing by secondary intention causes severe [[fibrosis]] and scarring. This can result in complete obstruction of the epididymal ducts (acting as a post-testicular cause of infertility), ultimately leading to sterility.

**Mnemonic**
To easily remember the common causative organisms by age group:
> **"C"**hlamydia & **"G"**onorrhea in **C**ollege **G**uys (Younger men)
> **"E"** coli & **"P"**seudomonas in **E**lderly **P**atients (Older men)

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
