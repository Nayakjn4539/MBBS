---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Appendix
up: 366
---
# Surgical Anatomy of Vermiform Appendix

### Introduction and Dimensions
The **veriform appendix** (worm-like appendage) is a blind-ended, narrow muscular tube. It is considered a vestigial organ but has immunological functions due to the presence of lymphoid tissue.

*   **Location:** It arises from the posteromedial aspect of the caecum, approximately **2 cm (1 inch)** below the ileocaecal valve.
*   **Identification:** The three taeniae coli of the caecum (taenia libera, taenia mesocolica, and taenia omentalis) converge at the base of the appendix. This is the **most constant anatomical landmark** to locate the appendix during surgery, particularly the **anterior taenia coli**.
*   **Dimensions:**
    *   **Length:** Varies widely, usually between **7.5 cm and 10 cm** (range 2–20 cm).
    *   **Diameter:** 3–8 mm. The lumen is narrow, described as **matchstick size** (1–3 mm), making it prone to obstruction.

> [!warning] Diagram Alert
> Drawing showing the caecum, the three taeniae coli converging at the base of the appendix, and the terminal ileum

### Positions of the Appendix
While the base of the appendix is constant, the tip can be found in various positions, often described as the hands of a clock. This variability dictates the clinical presentation and surgical approach.

| Position | Approximate Frequency | Anatomical Description | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **Retrocaecal** | **60–75% (Most Common)** | Lies behind the caecum or ascending colon. | May cause flank pain; can mimic [[pyelonephritis]] due to proximity to the ureter. |
| **Pelvic** | **20–30%** | Hangs down over the pelvic brim into the true pelvis. | Can irritate the bladder (frequency/dysuria) or rectum (diarrhoea); mimics [[pelvic inflammatory disease]]. |
| **Pre-ileal** | < 1% | Anterior to the terminal ileum. | High risk of generalized [[peritonitis]] if perforated. |
| **Post-ileal** | < 1% | Posterior to the terminal ileum. | May present with vague symptoms; missed early. |
| **Subcaecal** | 2% | Below the caput caeci. | Can become adherent to the abdominal wall. |
| **Promontoric** | Rare | Pointing towards the sacral promontory. | |
| **Paracaecal** | Rare | Along the lateral side of the caecum. | |

### Peritoneal Relations and Mesoappendix
The appendix is an intraperitoneal organ suspended by a mesentery known as the mesoappendix.
*   **Origin:** It arises from the lower surface of the mesentery of the terminal ileum.
*   **Shape:** It is a triangular fold of peritoneum.
*   **Contents:** It contains the appendicular artery, accompanying veins, lymphatics, and nerves.
*   **Features:** The mesoappendix is often shorter than the appendix itself, which causes the appendix to curl or become kinked. Occasionally, the tip of the appendix may be adherent to the testicular vessels or ureter.

### Blood Supply and Lymphatic Drainage
The vascular supply is critical in the pathogenesis of gangrenous appendicitis.

*   **Arterial Supply:** 
    *   Supplied by the **appendicular artery**, a branch of the inferior division of the ileocolic artery.
    *   It runs in the free border of the mesoappendix.
    *   **Clinical Importance:** It is an **end artery**. In acute appendicitis, rapid distension and thrombosis of this artery lead to ischaemia and gangrene of the tip.
    *   **Accessory Artery:** An accessory appendicular artery (of **Seshachalam**) may sometimes be present.

*   **Venous Drainage:**
    *   The **appendicular vein** drains into the **ileocolic vein**, which drains into the **superior mesenteric vein** (SMV) and eventually the **portal vein**.
    *   **Clinical Importance:** Spreading infection can cause thrombus formation in the portal system, leading to **portal pyaemia** or pylephlebitis (rare but fatal complication).

*   **Lymphatic Drainage:** 
    *   Lymph drains into the lymph nodes within the mesoappendix and then to the **ileocolic lymph nodes**.

> [!warning] Diagram Alert
> Flowchart of the blood supply showing Ileocolic artery -> Appendicular artery (end artery) supplying the appendix

### Nerve Supply and Referred Pain
The innervation determines the shifting pattern of pain in [[acute appendicitis]].

*   **Sympathetic Supply:** Derived from **T9 and T10** spinal segments via the superior mesenteric plexus.
*   **Visceral Pain:** Initial inflammation causes visceral pain referred to the **umbilicus** (dermatome T10).
*   **Somatic Pain:** As inflammation progresses to involve the parietal peritoneum, somatic pain localizes to the **Right Iliac Fossa** (RIF).

### Microscopic Anatomy (Histology)
*   **Lining:** Lined by columnar cell intestinal mucosa of the colonic type.
*   **Lymphoid Tissue:** The submucosa contains numerous **lymphatic aggregations** or follicles. Due to this abundance, the appendix is often referred to as the **"Abdominal Tonsil"**. This tissue hypertrophies in childhood and early adulthood, which is a key factor in the etiology of appendicitis (luminal obstruction).
*   **Neuroendocrine Cells:** The base of the crypts contains **argentaffin cells** (Kulchitsky cells). These are the origin of **neuroendocrine tumours** (carcinoids), which are the most common tumours of the appendix.

### Surgical Landmarks and Anomalies
*   **McBurney's Point**: The surface marking for the base of the appendix. It is located at the junction of the **medial 2/3 and lateral 1/3** of the line joining the umbilicus to the anterior superior iliac spine (ASIS).
*   **Congenital Anomalies:**
    *   **Agenesis:** Extremely rare.
    *   **Left-sided Appendix:** Seen in situs inversus or intestinal malrotation.
    *   **Duplication:** Rare; classified by Wallbridge (Type A, B, C).
    *   **Diverticula:** Can be congenital or acquired; false diverticula are more common.

---
### Mnemonics
*   **Positions of Appendix:** "Wakeley's Clock" – **R**etrocaecal (12 o'clock), **P**elvic (4 o'clock), **S**ubcaecal (6 o'clock), **P**re-ileal (2 o'clock), **P**ost-ileal (2 o'clock), **P**romontoric (2 o'clock).
*   **Pain Shift:** **U**mbilicus (Visceral/T10) to **R**ight Iliac Fossa (Somatic/Parietal).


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
