---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 576
Date: 2026-09-18
Time: 19:12
video link:
---

# Abdominal paracentesis

### **Abdominal Paracentesis (Ascitic Tap)**

Abdominal paracentesis, also known as an ascitic tap, is an invasive medical procedure used to access the peritoneal cavity to obtain [[peritoneal fluid]] for diagnostic or therapeutic purposes.

#### **Indications**
**Diagnostic Indications**
*   To ascertain the nature and etiology of the fluid causing [[ascites]].
*   To determine whether [[peritonitis]] or abnormal infiltration is present.
*   To recover the causative organism in suspected intra-abdominal infections.

**Therapeutic Indications**
*   To relieve tension, abdominal discomfort, and respiratory embarrassment caused by the accumulation of large volumes of abdominal fluid. 
*   *Note:* Therapeutic removal by mechanical means is less commonly required today due to advancements in the medical treatment of the primary causes of ascites.

#### **Pre-Procedure Preparation**
*   **Consent:** Obtain informed written consent from the parents or guardians.
*   **Positioning:** Place the patient in a **supine position**.
*   **Bladder Emptying:** Ensure the [[urinary bladder]] is completely emptied prior to the procedure to avoid inadvertent puncture.
*   **Sedation:** Diagnostic taps generally require no sedation unless the child is exceptionally restless. Therapeutic taps and procedures in anxious children may require appropriate [[sedation]].
*   **Percussion:** The area chosen for needle insertion must be strictly dull to percussion to ensure the presence of fluid and to avoid puncturing an enlarged liver, [[spleen]], or [[bladder]].

#### **Preferred Sites for Puncture**
Careful site selection is crucial to avoid the puncture of underlying [[blood vessels]] (like the inferior epigastric vessels) or abdominal viscera.
1.  **Left Lower Quadrant:** This is usually the preferred site because critically ill children may have cecal distension on the right side. The puncture is made lateral to the rectus abdominis muscle, at roughly two-thirds the distance between the umbilicus and the anterior superior iliac spine.
2.  **Midline (Linea Alba):** Midway between the umbilicus and the symphysis pubis. This site is often used if the ascites is gross.
3.  **Flanks:** At the level of the umbilicus if the fluid accumulation is less gross.

> [!warning] Diagram Alert
> Illustration showing the abdomen with preferred sites for paracentesis marked at the linea alba midway between umbilicus and symphysis pubis, and lateral to the rectus abdominis muscle in the left lower quadrant

#### **Procedure / Technique**
1.  **Asepsis:** Clean the skin meticulously with an antiseptic solution (such as 2% iodine in 70% ethanol or povidone-iodine).
2.  **Local Anesthesia:** Infiltrate the chosen site with 1% lignocaine subcutaneously using a small needle to produce a skin wheal. The tissues of the abdominal wall down to the peritoneum are similarly anesthetized.
3.  **Z-Tracking Technique:** To minimize the risk of continuous fluid leakage post-procedure, tilt or stretch the skin anteriorly/laterally so that further needle infiltration into the subcutaneous tissue is in a different plane.
4.  **Insertion:** 
    *   *For a diagnostic tap:* Insert an intravenous needle or a short plastic cannula (over-the-needle catheter) using the Z-tracking technique, at an angle perpendicular to the skin.
    *   *For a therapeutic tap:* A small nick may be made in the skin with a scalpel blade. A small trocar and cannula, or a disposable polyvinyl tube (similar to a peritoneal dialysis catheter), is introduced through the skin, subcutaneous tissue, muscles, and peritoneum using an introducer.
5.  **Aspiration:** Apply continuous negative pressure using a syringe until peritoneal fluid is aspirated. 
    *   *For diagnostics:* Aspirate approximately 10-15 mL of fluid.
    *   *For therapeutics:* Allow the fluid flow to be controlled, emptying the abdomen gradually over a period of 15-30 minutes. If performing a large-volume paracentesis, a catheter should be left in place to facilitate drainage.
6.  **Post-Procedure Care:** Once the required amount of fluid is withdrawn (and no more is available), remove the needle, tube, or cannula. Release the skin (if Z-tracking was used) to seal the needle track. If the tension of the ascites has been removed, bring the edges of the hole into apposition using a plaster strip, cutaneous suture, or clip. Clean off the remaining iodine with alcohol.

#### **Fluid Analysis**
The aspirated peritoneal fluid should be promptly sent to the laboratory for comprehensive analysis, which may include:
*   **Microbiology:** Gram stain and cultures to isolate specific pathogens.
*   **Biochemistry:** [[Pancreatic amylase\|Amylase]], [[lactate dehydrogenase]] (LDH), [[bilirubin]], [[albumin]], and total [[Protein|protein]].
*   **Pathology:** Cell count (total and differential) and cytology to evaluate for malignant cells.

#### **Complications**
Although generally safe when performed correctly, potential complications include:
*   **Hemorrhage:** Can occur from the puncture of abdominal wall vessels or intra-abdominal organs.
*   **Fluid Leak:** Persistent leakage of ascitic fluid from the puncture site.
*   **Visceral Injury:** Inadvertent intestinal perforation or bladder perforation.
*   **Hypotension:** May occur if excessively large volumes of fluid are removed rapidly, leading to major fluid shifts and circulatory collapse.
*   **Infection:** Introduction of skin flora into the abdominal cavity, leading to secondary peritonitis.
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

