---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 591
---

# Van Den Bergh Test

The Van Den Bergh test is a specific biochemical laboratory test used to detect and differentiate the types of [[bilirubin]] present in the blood serum. It is highly valuable for diagnosing and differentiating the underlying causes of [[jaundice]] (hyperbilirubinemia).

#### Principle of the Test
The test is based on a chemical reaction where bilirubin reacts with **Ehrlich's diazo reagent** to form a reddish-purple colored complex known as **azobilirubin**. 

*   **Ehrlich's diazo reagent** is freshly prepared by mixing two solutions:
    *   **Solution A:** Sulfanilic acid dissolved in concentrated [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl).
    *   **Solution B:** Sodium nitrite dissolved in water.
*   When mixed, these form diazotized sulfanilic acid, which acts as the active reacting agent.

#### Types of Reactions and Clinical Interpretations
Depending on the water-solubility of the bilirubin present in the serum, the reaction manifests in three distinct ways:

**1. Direct Positive Reaction**
*   **Mechanism:** When the serum is mixed with the diazo reagent, a purple color develops *immediately* (usually within 30 seconds). 
*   **Target Entity:** This detects **[[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]]** (bilirubin glucuronide), which is water-soluble and freely available to react with the aqueous reagent without the need for any accelerators.
*   **Clinical Indication:** A direct positive test indicates **[[Post-Hepatic Jaundice|obstructive jaundice]]** (post-hepatic jaundice), where a blockage in the biliary tract causes conjugated bilirubin to regurgitate back into the bloodstream.

**2. Indirect Positive Reaction**
*   **Mechanism:** No color change is observed initially. However, when an organic solvent like methanol (alcohol) is added, the purple color develops (usually after 30 minutes).
*   **Target Entity:** This detects **[[Bilirubin Metabolism|unconjugated bilirubin]]** (free bilirubin), which is water-insoluble (lipid-soluble) and tightly bound to [[albumin]]. The alcohol acts to dissolve the unconjugated bilirubin and detach it from the albumin, allowing the diazo reaction to take place.
*   **Clinical Indication:** An indirect positive test indicates **hemolytic jaundice** (pre-hepatic jaundice), where excessive destruction of erythrocytes leads to an overload of unconjugated bilirubin in the blood that exceeds the liver's conjugation capacity.

**3. Biphasic Reaction**
*   **Mechanism:** A purple color appears immediately upon adding the diazo reagent (direct positive), and the color *intensifies* further upon the addition of alcohol (indirect positive).
*   **Target Entity:** This indicates the presence of abnormally high levels of both **conjugated bilirubin** and **unconjugated bilirubin**.
*   **Clinical Indication:** A biphasic test strongly suggests **hepatocellular jaundice** (hepatic jaundice) caused by liver damage (e.g., [[Acute viral Hepatitis\|viral hepatitis]], cirrhosis, or hepatotoxins). Liver cell damage impairs both the conjugation of incoming bilirubin and the excretion of whatever bilirubin manages to get conjugated, raising the levels of both forms in the blood.

> [!warning] Diagram Alert
> flowchart showing the stepwise interpretation of van den bergh test in different types of jaundice

#### Comparison of Bilirubin Properties and Test Outcomes

| Feature | Unconjugated Bilirubin (Free) | Conjugated Bilirubin |
| :--- | :--- | :--- |
| **Water Solubility** | Insoluble | Soluble |
| **Alcohol Solubility** | Soluble | Soluble |
| **Plasma Transport** | Bound to albumin | Free / unbound |
| **Van Den Bergh Reaction** | Indirect Positive | Direct Positive |
| **Renal Excretion (Urine)** | Absent (Cannot be filtered) | Present (Easily filtered) |
| **Primary Elevation Condition** | Hemolytic Jaundice | Obstructive Jaundice |

#### Easy Mnemonic to Remember Jaundice Reactions
To remember which type of bilirubin and jaundice matches which Van Den Bergh reaction, use **"HI DOC"**:
*   **H**emolytic = **I**ndirect (Unconjugated Bilirubin)
*   **D**irect = **O**bstructive **C**onjugated (Conjugated Bilirubin)
*   *(And by elimination, Hepatic/Hepatocellular is Biphasic since it sits in the middle and suffers from both defects).*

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
