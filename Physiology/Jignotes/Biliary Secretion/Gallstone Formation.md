---
status: pending
tags: []
subject: Physiology
topic: Biliary Secretion
up: 655
---

# Gallstone Formation

### Gallstone Formation (Cholelithiasis)

[[Cholelithiasis]] refers to the presence of gallstones within the biliary tract, primarily developing in the gallbladder or bile ducts. This is a common clinical condition where normal components of [[bile]] precipitate into solid stones, potentially causing severe [[Chronic abdominal pain|abdominal pain]], biliary obstruction, and [[inflammation]].

#### Types of Gallstones
There are two primary types of gallstones based on their biochemical composition:

| Feature | Cholesterol Stones | Calcium Bilirubinate Stones (Pigment Stones) |
| :--- | :--- | :--- |
| **Prevalence** | Most common (approx. 85% of cases in the US and Europe). | Less common (approx. 15%). |
| **Composition** | Predominantly [[cholesterol]]. | Predominantly calcium bilirubinate. |
| **Morphology** | Usually large in size; patients may have just one or two stones. | Usually small and multiple; patients often have more than 50 stones in the gallbladder. |

#### Pathophysiology and Mechanisms of Formation
[[Bile salts]] and lecithin (a [[phosphatidylcholine]]) normally act to solubilize highly insoluble cholesterol by forming mixed micelles. Gallstones form when the delicate balance of these biliary constituents is disrupted. The formation of cholesterol stones primarily depends on three major factors:

1.  **Supersaturation of bile with cholesterol:** Occurs when cholesterol concentration is excessively high or when bile salts and lecithin concentrations are too low to maintain cholesterol in micellar solution. Cholesterol crystals begin to precipitate from the supersaturated solution.
2.  **Bile stasis (Decreased bile flow):** Decreased gallbladder emptying or prolonged fasting sequesters bile in the gallbladder for too long, promoting stone formation.
3.  **Nucleation factors:** The presence of agents that favor the formation of stones from supersaturated bile. [[Glycoproteins]] in gallbladder mucus often serve as a nucleus or "seed" around which the cholesterol precipitates and grows.

*Other contributing mechanisms include:*
*   Excessive absorption of water from bile, concentrating cholesterol.
*   Excessive absorption of [[bile acids]] from bile, disrupting the micelle balance.
*   Inflammation of the gallbladder epithelium.

> [!warning] Diagram Alert
> ternary phase diagram showing the relationship between cholesterol, bile salts, and lecithin concentrations to illustrate the zone of cholesterol supersaturation and crystallization

#### Risk Factors
The classic risk factors for developing cholesterol stones are easily remembered by a popular medical mnemonic.

> **Mnemonic: The "5 F's" of Gallstones**
> *   **F**emale: Higher prevalence in women due to the effects of [[estrogen]], which increases hepatic cholesterol secretion.
> *   **F**orty: Most common in the 40 to 50 age group.
> *   **F**at: Associated with obesity and high fat diets.
> *   **F**ertile: Increased risk in women who have borne children (multiparity).
> *   **F**air: More prevalent in Caucasian/fair-skinned populations.

#### Clinical Features and Complications
Most gallstones remain asymptomatic ("silent stones") as long as they reside undisturbed in the gallbladder. Symptoms and complications arise primarily when stones migrate:
*   **Biliary Colic:** Severe, spasmodic, or colicky epigastric pain occurs when a stone passes through and transiently obstructs the biliary ducts.
*   **Fat Intolerance:** Patients often exhibit poor tolerance to large, fatty meals.
*   **[[Acute Cholecystitis]]:** Chronic gallstone presence or acute impaction can lead to inflammation of the gallbladder.
*   **[[Jaundice]]:** Caused by severe obstruction of the common bile duct, leading to retention of biliary constituents and regurgitation of [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] into the blood.
*   **[[Acute Pancreatitis]]:** If a gallstone lodges distally at the sphincter of Oddi or ampulla of Vater, it can block the pancreatic duct, triggering acute autodigestion of the [[pancreas]].

#### Diagnosis and Management

**Diagnosis:**
*   **[[Ultrasonography]] and [[Computed Tomographyscan|Computed Tomography]] (CT):** The most widely used, non-invasive methods for visualizing the gallbladder and detecting stones.
*   **Nuclear cholescintigraphy:** Uses technetium-99m-labeled derivatives to provide images of the biliary tree and observe gallbladder emptying in response to [[cholecystokinin]] (CCK).

**Management/Therapeutic Highlights:**
*   **[[Cholecystectomy]]:** The definitive surgical cure for patients with recurrent, symptomatic cholelithiasis. It is most commonly performed laparoscopically and is not detrimental to long-term health.
*   **Endoscopic retrograde cholangiopancreatography (ERCP):** Small stones lodged in the biliary tree can be retrieved endoscopically by inserting a small snare through the sphincter of Oddi.
*   **Oral Dissolution Agents:** May dissolve small cholesterol stones, though the process is slow and stones frequently recur once therapy is discontinued.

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
