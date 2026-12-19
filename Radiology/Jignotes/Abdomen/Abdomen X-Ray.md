---
status: pending
tags: []
subject: Radiology
topic: Abdomen
up: 99
---

# Normal Abdomen X-Ray
## Standard Radiographic Views and Positioning
To accurately assess the abdomen, specific views are utilized based on the clinical indication. A standard acute abdomen series traditionally consists of a supine abdominal film and an erect chest radiograph.

*   **Supine View:** This is the single most useful abdominal film. It evaluates the distribution of gas, the calibre of the bowel, and the displacement of organs by soft-tissue masses. 
    *   *Coverage:* The film must include the area from the diaphragm down to the hernial orifices (obturator foramen). 
    *   *Preparation:* Whenever possible, the patient's urinary bladder should be emptied before acquiring the supine radiograph.
*   **Erect View:** Taken with the patient standing. It is primarily used to assess for air-fluid levels and free intraperitoneal gas, although an erect chest X-ray is actually much more sensitive for detecting small amounts of subdiaphragmatic free gas.
*   **Left Lateral Decubitus (LLD):** The patient lies on their left side, and a horizontal X-ray beam is used. This is the projection of choice to demonstrate a small pneumoperitoneum if a patient is too ill to sit or stand. Free gas will rise and get trapped between the right lateral margin of the liver and the right abdominal wall.
*   *Crucial Timing Principle:* For any horizontal-ray film (Erect or LLD) intended to detect free air, the patient must remain in that position for **10 minutes** prior to exposure to allow the gas enough time to rise to the highest point.

## The Five Basic Radiographic Densities
Understanding abdominal plain films requires a firm grasp of the five basic radiographic densities. Because different tissues absorb X-rays differently, they appear in varying shades of black, grey, and white.
In order of *increasing brightness* (from black to white), these are:
1.  **Gas (Air):** Appears completely black (e.g., air in the stomach or lungs).
2.  **Fat:** Appears dark grey.
3.  **Fluid / Soft Tissue:** Appears light grey. Vissolid organs (liver, spleen), muscles, and fluid-filled bowel all share this density.
4.  **Bone:** Appears bright/white due to calcium content.
5.  **Metal:** Appears intensely white (e.g., surgical clips, foreign bodies).

## The "Free ABDO" Systematic Approach
To avoid missing critical findings on an abdominal X-ray, use the easy-to-remember **Free ABDO** mnemonic to systematically evaluate every film.

| Mnemonic Component | Evaluation Focus | Key Explanations & Normal Findings |
| --- | --- | --- |
| **Free** (Free Fluid) | Paracolic gutters and central pooling | Ascites/blood has the same fluid density as bowel. Look at the distance between the lateral flank fat stripe and the adjacent colon. Normally, this distance should **not be greater than the width of a pinky finger**. |
| **A** (Air) | Inside vs. Outside the bowel lumen | **Normal:** Gas is strictly inside the bowel lumen.<br>**Abnormal:** Free intraperitoneal air, retroperitoneal air, branching air in the liver, or air in the bowel wall (pneumatosis). |
| **B** (Bowel Wall) | Thickness and mucosal patterns | Normal bowel walls are thin. You cannot normally see the outer wall of the bowel because it blends with adjacent fluid-density structures. If both the inner and outer walls are visible, it indicates free air outside the bowel (Rigler's sign). |
| **D** (Densities) | Bones and abnormal calcifications | Scan the bones (spine, pelvis) for lesions. Look for abnormal white densities like appendicoliths, gallstones, renal stones, or aortic calcifications. |
| **O** (Organs) | Solid organ contours | Evaluate the outlines of the liver, spleen, kidneys, and bladder. They should be normally sized without gross enlargement or loss of contour. |

## Normal Gas Patterns and Bowel Anatomy
Gas is a natural contrast agent in the abdomen. The bowel contains variable amounts of gas, and assessing its distribution is key.
*   **Stomach:** The gastric bubble is normally seen in the Left Upper Quadrant (LUQ). On supine films, the gastric rugae can be identified. On erect films, a long air-fluid level in the gastric fundus is a completely normal finding.
*   **Duodenum:** The duodenal cap is often gas-filled and frequently contains a normal fluid level on erect films.
*   **Small Bowel:** Contains variable amounts of gas. The presence of a small number of short fluid levels in the small bowel is a normal physiological finding. 
*   **Large Bowel (Colon):** Usually contains gas and faecal residue. Colonic fluid levels are a normal finding; notably, 18% of normal individuals will have a caecal fluid level.
*   **Meteorism:** Sometimes, gas-filled, slightly dilated loops of bowel containing relatively little fluid are seen. This appearance, termed meteorism, is normal but can sometimes be difficult to distinguish from early obstruction or renal colic without clinical correlation.

## Soft Tissue Outlines and Fat Stripes
Solid organs are predominantly fluid density. We are only able to see their outlines on an X-ray because they are surrounded by fat, which is of a lower radiographic density (darker grey).
*   **Posterior Extraperitoneal Fat Pad:** This layer of fat completely surrounds the kidneys, psoas muscles, and the posterior borders of the liver and spleen, creating a natural silhouette that allows these structures to be visualized. 
*   **Flank Fat Stripes:** Located bilaterally adjacent to the ascending and descending colon. They help rule out ascites if they are closely applied to the colon wall.

### Normal Variations in Organ Visualization
It is crucial to know that failing to see an organ outline is not always pathological. Normal variations exist:
*   **Psoas Muscles:** The right psoas outline is naturally blurred or invisible in 19% of normal adults, and absent in 52% of normal children. Do not overcall pathology based solely on an absent psoas shadow.
*   **Spleen:** The lower border of the spleen is only visualised in 58% of normal individuals.
*   **Properitoneal Fat Line:** This is naturally lost or invisible in 18% of normal people.

## Abdominal Cavity Compartments
When assessing the abdomen, mentally divide the structures into their respective cavities. 

| Compartment | Anatomical Boundaries & Features | Normal Contents |
| --- | --- | --- |
| **Peritoneal Cavity** | Lined by a thin layer of peritoneum that wraps around most of the bowel. Forms lateral recesses called paracolic gutters. | Stomach, jejunum, ileum, transverse colon, sigmoid colon, spleen, and most of the liver. |
| **Retroperitoneal Cavity** | Located posteriorly, behind the peritoneal cavity. | Pancreas, kidneys, psoas muscles, aorta, bladder, ascending colon, descending colon, and rectum. |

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
