---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 662
---
# Appendix

### vermiform appendix

The appendix is a narrow, worm-like, blind-ended tubular diverticulum that originates from the posteromedial wall of the caecum. It develops from the distal narrow portion of the caecal bud, which arises from the post-arterial segment of the midgut loop.

#### Dimensions and Features
*   **Length:** Varies widely from 2 to 20 cm, with an average length of 9 cm. It is generally longer in children compared to adults. 
*   **Diameter:** Approximately 5 mm.
*   **Lumen:** Very narrow and angular, which may become completely obliterated after mid-adult life.
*   **Orifice:** It opens into the caecum about 2 cm below the ileocaecal orifice. This opening is occasionally guarded by an indistinct semilunar mucosal fold known as the **valve of Gerlach**.
*   **Morphological Distinctions:** Unlike the rest of the large intestine, the appendix lacks taeniae coli, sacculations (haustra), and appendices epiploicae. 

#### Mesoappendix (Peritoneal Relations)
The appendix is an intraperitoneal organ suspended by a small, triangular fold of peritoneum called the mesoappendix.
*   **Attachments:** It attaches the appendix to the posterior surface of the lower end of the mesentery of the ileum.
*   **Contents:** The mesoappendix encloses the appendicular vessels, nerves, lymph nodes, and lymphatic vessels.

#### Positions of the Tip
While the base of the appendix is reliably fixed, its tip is highly mobile and can point in several directions. These anatomical positions are classically described using a clock-face analogy relative to the caecum,,:

| Position | Clock-Face Analogy | Anatomical Description |
| :--- | :--- | :--- |
| **Retrocaecal** | 11 or 12 o'clock | The most common position; the tip lies behind the caecum. |
| **Splenic / Pre-ileal** | 1 o'clock | The tip points upward and medially, anterior to the terminal ileum. |
| **Post-ileal** | 2 o'clock | The tip points upward and medially, posterior to the terminal ileum. |
| **Pelvic** | 4 o'clock | The appendix descends inferiorly into the lesser pelvis. |
| **Subcaecal** | 6 o'clock | The tip points directly downward, below the caecum. |

> [!warning] Diagram Alert
> Clock-face representation showing the various anatomical positions of the vermiform appendix relative to the caecum

*Mnemonic for the positions of the appendix:*
**P**romptly **R**emove **S**everely **P**ainful **P**arts
(**P**elvic, **R**etrocaecal, **S**ubcaecal, **P**re-ileal, **P**ost-ileal)

#### Blood Supply
*   **Arterial Supply:** Blood is supplied entirely by the appendicular artery, a branch of the ileocolic artery (which itself is a branch of the superior mesenteric artery). Crucially, the appendicular artery is an *end artery*.
*   **Venous Drainage:** The appendicular vein drains into the ileocolic vein, which subsequently empties into the superior mesenteric vein to join the portal venous system.

#### Lymphatic Drainage
Lymphatic fluid drains into one or two nodes located within the mesoappendix. From here, it travels to the ileocolic lymph nodes and ultimately drains into the superior mesenteric lymph nodes.

#### Nerve Supply
*   **Sympathetic Innervation:** Nerve fibers arise from the **T10 spinal segment** and travel via the lesser splanchnic nerve.
*   **Parasympathetic Innervation:** Supplied by fibers from the Vagus nerve (Cranial Nerve X).

#### Histological Features
*   The appendix is often referred to as the "abdominal tonsil" due to the presence of prominent and numerous lymphatic nodules with germinal centers clustered within its submucosa and lamina propria.
*   The mucosa is lined by simple columnar epithelium with numerous goblet cells, featuring invaginated intestinal glands (crypts of Lieberkühn).
*   The muscularis externa has a continuous inner circular and outer longitudinal smooth muscle layer, with parasympathetic ganglia of the myenteric plexus located between them. 

#### Clinical Correlation
*   **Appendicitis:** Inflammation of the appendix is a common medical emergency, particularly in adolescents. The narrow lumen is easily obstructed by a faecolith (hardened stool) or swollen lymphoid tissue, initiating the inflammatory process.
*   **Referred Pain:** The initial pain of acute appendicitis is dull and referred to the umbilical region. This occurs because the visceral pain fibers from the appendix travel to the T10 spinal segment, which is the same dermatome segment that provides somatic sensory innervation to the skin around the umbilicus.
*   **McBurney's point:** As the inflammation worsens and irritates the overlying parietal peritoneum, the pain shifts and localizes to the right iliac fossa. Maximum point tenderness is clinically elicited at McBurney's point, which is located at the junction of the lateral one-third and medial two-thirds of a line drawn from the right anterior superior iliac spine to the umbilicus.
*   **Psoas Sign:** In cases where the appendix is retrocaecal, passively extending the patient's right hip stretches the underlying psoas major muscle. This friction against the inflamed appendix elicits a sharp, sudden pain, confirming a positive psoas test.
*   **Gangrene and Perforation:** Because the appendicular artery is a terminal end artery, acute swelling cuts off its own blood supply. This rapid ischemia increases the susceptibility to gangrene (tissue necrosis) and life-threatening perforation. 

> [!warning] Diagram Alert
> Surface anatomy of the abdomen demonstrating the location of McBurney's point relative to the umbilicus and anterior superior iliac spine

---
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
