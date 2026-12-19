---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 39
---

# Gastrointestinal Tract changes during Pregnancy

### Oral Cavity Changes

*   **Ptyalism**: Pregnant women may experience excessive salivation, which is often associated with nausea.
*   **Pregnancy gingivitis**: The gums frequently become hyperemic, spongy, and friable. They may bleed easily due to increased systemic vascularity and the influence of elevated [[Estrogen]] levels.

### Esophagus and Stomach

The upper gastrointestinal tract undergoes significant mechanical and hormonal modifications during pregnancy:
*   **Gastroesophageal sphincter Relaxation**: Mediated largely by [[Progesterone]] and [[Nitric oxide]], the tone of the lower esophageal sphincter is reduced. 
*   **Heartburn (Pyrosis) and [[Gastro-oesophageal reflux Disease|Gastroesophageal reflux disease]]**: The combination of sphincter relaxation and upward displacement of the stomach by the gravid uterus causes reflux of acidic gastric contents.
*   **Delayed [[Gastric emptying]]**: Gastric tone and motility are significantly decreased, prolonging the time it takes for the stomach to empty.
*   **Nausea and vomiting**: Highly prevalent in the first trimester (commonly termed "morning sickness"). It is driven by high circulating levels of [[Human chorionic gonadotropin]] and Progesterone. When severe, it can progress to [[Hyperemesis gravidarum]], which may be exacerbated by conditions like multifetal pregnancy or [[hydatidiform mole]].

### Intestines and Lower Gastrointestinal Tract

*   **Decreased Intestinal motility**: The smooth muscle of the intestines relaxes under the influence of Progesterone, significantly slowing down bowel transit times.
*   **[[Constipation]]**: Because of decreased motility, the transit time of food through the colon is prolonged, allowing for increased water absorption and resulting in hard stools.
*   **Anatomical Displacement**: The enlarging gravid uterus displaces the small and large intestines upwards and laterally. *Clinical Note:* The appendix is displaced superiorly and laterally towards the right flank, which can alter the classic pain presentation of acute Appendicitis during pregnancy.
*   **[[Hemorrhoids]]**: Slower venous return, pelvic venous congestion, mechanical pressure from the gravid uterus on the inferior vena cava, and straining due to Constipation collectively predispose the patient to developing enlarged hemorrhoids.

### Gallbladder and Biliary Tract

Pregnancy represents a highly lithogenic state for the biliary system:
*   **Gallbladder stasis**: Progesterone impairs gallbladder contraction, leading to delayed emptying, hypotonia, and stasis of bile.
*   **Increased Biliary cholesterol content**: Estrogen increases cholesterol secretion into the bile.
*   **[[Cholelithiasis|Gallstones]] (Cholelithiasis)**: The combination of biliary stasis and cholesterol supersaturation significantly increases the risk of developing biliary sludge and gallstones during pregnancy. 

### Liver and Hepatic Function

There are **no anatomical or histological changes** seen in the liver during normal pregnancy. However, the altered hormonal milieu leads to several clinical signs and laboratory changes:
*   **Cutaneous Manifestations**: High Estrogen levels lead to the appearance of Spider naevi (spider angiomas) and [[Rheumatic Fever|Palmar erythema]]. These are considered physiological in pregnancy and typically disappear after delivery.
*   **Hepatic Laboratory Values**: While the liver structurally remains the same, its synthetic functions and the effects of hemodilution alter several routine laboratory parameters. 

| Parameter | Change in Pregnancy | Physiological Reason |
| :--- | :--- | :--- |
| **Total serum protein** | Modest Decrease | Due to physiological hemodilution |
| **[[Albumin\|Serum albumin]]** | Modest Decrease (approx. 30%) | Due to physiological hemodilution |
| **Serum alkaline phosphatase** | **Increased** | Main source of the increase is the [[Placenta Functions\|Placenta]], not hepatic distress |
| **[[Fibrinogen]]** | Increased | Elevated hepatic synthesis due to estrogen |
| **[[Iron\|Transferrin]]** | Increased | Increased production of hormone-binding proteins |
| **[[Ceruloplasmin]]** | Increased | Elevated hepatic synthesis |
| **Transaminases (AST/ALT)** | Unchanged | Normal hepatic cell integrity is maintained |

> [!warning] Diagram Alert
> Flowchart showing the effect of pregnancy hormones (Progesterone/Estrogen) on the gastrointestinal tract smooth muscles and resulting clinical symptoms like heartburn, constipation, and gallstones

### Helpful Mnemonic: PRO-GI
Use **PRO-GI** to remember the major Gastrointestinal changes in pregnancy:
*   **P**rogesterone relaxes smooth muscle (Decreased tone & motility)
*   **R**eflux & Pyrosis (Lower esophageal sphincter relaxation)
*   **O**bstipation / Constipation (Increased water absorption)
*   **G**allstones & Gallbladder stasis (Lithogenic bile)
*   **I**ncreased Alkaline Phosphatase (Originating from the Placenta)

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
