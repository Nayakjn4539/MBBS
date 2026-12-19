---
status: pending
tags: []
subject:
topic:
up: 151.3
Date: 2026-06-27
Time: 06:39
video link:
---
# Ecbolics

**Definition:** **Ecbolics** are pharmacological agents that act _directly_ on the uterus to **increase uterine contractions**. However, they _do not_ relax or dilate the cervical canal and external os, which is a necessary physiological step for the actual expulsion of the fetus.

### Medicolegal Importance

In forensic medicine, ecbolics are primarily encountered as **abortifacient drugs**. They are frequently misused by unskilled or semi-skilled abortionists (quacks, dais) to procure criminal abortion. Because they force the uterus to contract against a closed cervix, they often fail to produce abortion in early pregnancy and instead lead to severe maternal systemic toxicity or death.

---

### Examples and Mechanisms of Important Ecbolics

1. **Ergot (Most Common)**
    
    - **Source:** Extracted from _Claviceps purpurea_, a fungus that grows on rye and other cereals.
    - **Active Principles:** Ergotoxine, ergotamine, and ergometrine.
    - **Action:** Uterine contracting action increases significantly as pregnancy advances. It frequently fails during the earlier months of pregnancy.
    - **Toxicity:** Causes severe circulatory side-effects, including arterial spasm, which can lead to _dry gangrene_ of the extremities.
2. **Lead**
    
    - **Form:** Commonly administered as pills made from _diachylon_ (lead oleate) or lead plaster.
    - **Action:** Produces intense tonic contractions of the uterus and exerts a direct toxic effect on the cells of the developing ovum.
    - **Toxicity:** Death of the fetus may occur at doses that do not severely affect the mother initially, but maternal symptoms of lead poisoning often appear before the actual abortion takes place.
3. **Quinine**
    
    - Exerts a direct action upon the uterus or uterine nerves, though its abortifacient action is highly uncertain and unreliable.
4. **Pituitary Extract**
    
    - Has a specific oxytocic effect on the uterine muscle, but its clinical abortifacient effect is significant only near term.
5. **Synthetic Oestrogens**
    
    - Do not typically have an abortifacient effect except when administered in very large, toxic doses.
6. **Other Ecbolics**
    
    - **Strychnine**
    - **Potassium permanganate** ($KMnO_4$) tablets
    - **Hydrastis canadensis** (acts similarly to ergot but with less intense action)
    - **Decoctions of cotton root bark, nitrobenzol, and picrotoxin**

---

### Mnemonic to Remember Ecbolics

To easily recall the common ecbolics used for criminal abortion, remember the funny phrase: **"P.S. QUEEN LIKES EXTRA CONTRACTIONS"**

- **P** - **P**ituitary extract / **P**icrotoxin / **P**otassium Permanganate
- **S** - **S**trychnine / **S**ynthetic oestrogens
- **Q** - **Q**uinine
- **L** - **L**ead (Diachylon pills)
- **E** - **E**rgot
- **C** - **C**otton root bark decoction

---

### Medicolegal Aspects of Criminal Abortion

- **Criminal Liability:** The administration of ecbolics to induce a miscarriage illegally falls under criminal abortion. This is punishable under **Section 88 of the Bharatiya Nyaya Sanhita (BNS)** (formerly **Section 312 IPC**).
- **Maternal Death:** If the administration of these toxic drugs results in the death of the pregnant woman, the offender is charged under **Section 90 BNS** (formerly **Section 314 IPC**).
- **Quackery:** Unskilled abortionists often use toxic doses of these systemic drugs because mild doses fail to dilate the cervix. This frequently results in poisoning cases being brought to the emergency department or mortuary.

---

### Autopsy Findings in Ecbolic-Induced Deaths

If a woman succumbs to the toxic effects of ecbolics during a criminal abortion attempt, the autopsy will reveal findings related both to the attempted abortion and the specific drug toxicity:

- **General Findings:**
    - The uterus may be intact but show signs of intense tonic contraction.
    - Hemorrhages between the uterus and placental membranes if partial separation occurred.
- **Ergot Toxicity:**
    - Degeneration of the intima of smaller arterioles and thrombus formation.
    - Signs of dry gangrene in the fingers, toes, or nose (Ergotism).
- **Lead Toxicity:**
    - _Burtonian line_ (a stippled blue line on the gingival margins).
    - Pallor, emaciation, and microscopic evidence of _basophilic stippling_ of RBCs.
- **Strychnine/Quinine Toxicity:**
    - Asphyxial signs, generalized congestion of organs, and specific alkaloid residues detectable in the viscera during chemical analysis.
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
