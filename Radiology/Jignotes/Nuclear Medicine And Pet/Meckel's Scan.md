---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 206
---

# Meckel's Scan

# Meckel's Scan (Tc-99m Pertechnetate Scintigraphy)

## Anatomical & Pathophysiological Basis
A Meckel's diverticulum is a true diverticulum that arises from the antimesenteric border of the distal ileum due to the incomplete obliteration of the **omphalomesenteric (vitelline) duct**. It is the most common congenital anomaly of the gastrointestinal tract. 

In children, the majority of symptomatic Meckel's diverticula contain **ectopic gastric mucosa**. This ectopic tissue secretes hydrochloric acid, which frequently leads to ulceration of the adjacent unprotected ileal mucosa, presenting classically as painless, brisk, bright red rectal bleeding. 

**Mnemonic: The Rule of 2s for Meckel's Diverticulum**
*   Occurs in **2%** of the population.
*   Located within **2 feet** (approx. 60 cm) of the ileocecal valve.
*   Typically **2 inches** in length.
*   Contains **2 types** of common ectopic tissue (Gastric and Pancreatic).
*   Most commonly presents before **2 years** of age.

## Radiopharmaceutical & Mechanism of Action
*   **Radiotracer:** Technetium-99m ($^{99m}$Tc) Sodium Pertechnetate.
*   **Dose:** Scaled by body weight/surface area for children (typically up to 200-400 MBq in adults, adjusted downward for pediatric patients).
*   **Mechanism:** $^{99m}$Tc-pertechnetate mimics chloride and is actively extracted from the blood by the **mucus-secreting goblet cells** of the gastric mucosa. It is taken up by both the normal stomach and any ectopic gastric mucosa present in a Meckel's diverticulum.

## Patient Preparation
Proper preparation is the key to preventing false negatives and false positives. 

1.  **Fasting:** Patients must fast prior to the study (adults starve overnight; infants withhold one feed). This ensures an empty stomach and reduces the baseline rate of gastric secretion.
2.  **Pharmacological Enhancement (H2 Blockers):** 
    *   *Why?* Under normal circumstances, pertechnetate is not only taken up by the gastric cells but also rapidly secreted into the bowel lumen. If this happens, the tracer travels down the small bowel and obscures the abdominal field. 
    *   *How?* An H2-receptor antagonist (like Cimetidine or Ranitidine) is administered (e.g., the evening before and the morning of the exam). This blocks the *release* of pertechnetate into the bowel lumen, effectively trapping the tracer within the ectopic gastric mucosal cells and dramatically improving lesion conspicuity.

## Imaging Technique
*   **Positioning:** Supine under the gamma camera, with the field of view encompassing the entire abdomen and pelvis.
*   **Acquisition:** Serial dynamic anterior images are obtained at **5-minute intervals for up to 30 to 45 minutes**. Oblique or lateral views may be added if necessary to separate overlying structures.
*   **Post-Micturition View:** Since a significant portion of the tracer is excreted by the kidneys into the bladder, a large amount of activity accumulates in the pelvis. The patient must empty their bladder at the end of the study to unmask a Meckel's diverticulum that might be hiding behind a full bladder.

## Image Interpretation
### The Normal Scan
*   Intense, progressively increasing tracer uptake is seen in the normal stomach.
*   Physiological activity is also visible in the thyroid gland, salivary glands, and the renal tract (kidneys, ureters, and urinary bladder).

### The Positive Meckel's Scan
*   A focal, rounded area of increased radiotracer uptake appears, most commonly located in the **Right Lower Quadrant (Right Iliac Fossa)** or the right side of the true pelvis.
*   **Crucial Diagnostic Feature:** The abnormal focus must appear at the **exact same time** and increase in **same intensity** as the normal gastric mucosa in the stomach. 

## Diagnostic Pitfalls (False Positives and False Negatives)

Diagnostic accuracy relies heavily on recognizing mimics. Keep in mind that any structure with increased blood pool or hyperemia can simulate a Meckel's diverticulum.

| Category | Causes | Radiological Explanation & Key Differentiating Features |
| :--- | :--- | :--- |
| **False Positives** <br>*(Mimics of Meckel's)* | <ul><li>**Duplication Cysts**</li><li>**Bowel Inflammation / Obstruction**</li><li>**Active GI Bleeding**</li><li>**Vascular Lesions**</li><li>**Renal/Urinary Tract Activity**</li></ul> | <ul><li>**Duplication Cysts:** Often contain identical ectopic gastric mucosa. Indistinguishable on scan, but surgically relevant.</li><li>**Inflammation (e.g., Intussusception/Appendicitis):** Hyperemia leads to blood pool tracer accumulation. Unlike true Meckel's, this activity usually fades or does not perfectly parallel the stomach's uptake curve.</li><li>**Active Bleeding (e.g., Peptic Ulcer):** Extravasation of blood-pool tracer into the lumen.</li><li>**Vascular Lesions:** Aneurysms or vascular malformations trap tracer due to high localized blood pool.</li><li>**Urinary Tract:** Ectopic kidney, hydronephrosis, or a bladder diverticulum can pool excreted tracer. *Tip: Lateral views and post-micturition images help rule this out.*</li></ul> |
| **False Negatives** <br>*(Missed Meckel's)* | <ul><li>**Lacking Gastric Mucosa**</li><li>**Masked by Bladder**</li><li>**Technical Failure**</li></ul> | <ul><li>**No Gastric Mucosa:** A Meckel's diverticulum only lights up if it contains *functioning* ectopic gastric mucosa. Many (especially in adults) do not.</li><li>**Masked by Bladder:** If the diverticulum sits deep in the pelvis, intense physiological bladder activity will completely obscure it. Always perform a post-void image.</li><li>**Technical Failure:** Always check the upper abdomen. If the normal stomach fails to light up, the study is technically invalid.</li></ul> |

**Mnemonic for False Negatives: M A S K**
*   **M**ucosa missing (no gastric tissue present)
*   **A**natomically hidden (behind a full bladder)
*   **S**ecreted away (failure to use H2 blockers washes tracer into the bowel)
*   **K**inetic failure (poor tracer tag, verify stomach uptake first!)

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
