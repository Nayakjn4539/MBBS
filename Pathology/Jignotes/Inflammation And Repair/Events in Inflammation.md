---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 37
---

# Events in Inflammation

The process of [[Acute Inflammation]] consists of a rapid, highly coordinated response to tissue injury or infection. It is broadly classified into two major sequential processes: [[Events in Inflammation#Vascular Events|Vascular Events]] and [[Events in Inflammation#Cellular Events|Cellular Events]].

### Vascular Events

`Vascular Events` involve changes in the microcirculation that lead to the accumulation of fluid and plasma proteins in the affected tissue.

**1. Changes in Vascular Caliber and Flow (Haemodynamics)**

- **Transient Vasoconstriction:** This is the earliest event, consisting of a brief constriction of `arterioles lasting from a few seconds to a few minutes.
- **Vasodilation:** Following the initial constriction, there is a progressive dilatation of `arterioles` and `capillary beds. This results in increased local blood flow, which is clinically responsible for the classic signs of **Rubor** (redness) and **Calor** (heat).
- **Stasis:** As fluid leaks out of the microvasculature, the blood becomes more viscous and sluggish, leading to the slowing of blood flow known as `stasis. This allows [[Functions of Blood|leukocytes]] to settle out of the central blood column and move toward the vessel periphery.

**2. Increased Vascular Permeability (Vascular Leakage)**

- This is the most critical event of `Acute Inflammation`.
- The leakage of protein-rich fluid (`exudate) into the extravascular compartment leads to **Tumor** (swelling/[[edema]]).
- **Mechanisms of increased permeability:**
  - _Endothelial cell contraction:_ Widening of intercellular gaps in venules, primarily mediated by [[histamine]], [[bradykinin]], and [[leukotrienes]]. This is known as an immediate transient response.
  - _Direct endothelial injury:_ Results in immediate and sustained leakage due to endothelial cell necrosis and detachment (e.g., severe burns, aggressive bacterial infections).
  - _Leukocyte-mediated endothelial injury:_ Activated [[Leukocyte Classification#Neutrophils|neutrophils]] adhering to the endothelium release proteolytic enzymes and [[reactive oxygen species]] that directly damage [[Mechanisms maintining Fluidity of Blood|endothelial cells]].

> [!warning] Diagram Alert
> Flowchart depicting the sequence of vascular events in acute inflammation from transient vasoconstriction to vasodilation, stasis, and resulting edema

### Cellular Events

`Cellular Events` revolve around the recruitment of `leukocytes` (primarily `neutrophils` initially, and later [[macrophages]]) from the intravascular space to the extravascular tissue to eliminate the offending agent.

**1. Leukocyte Recruitment (Extravasation)**
The journey of `leukocytes` from the vessel lumen to the tissue involves a sequence of overlapping steps:

- **Margination and Pavementing:** Due to `stasis`, `leukocytes` fall out of the central axial column of blood flow and redistribute along the endothelium.
- **Rolling:** Leukocytes transiently and loosely bind to the `endothelial cells`, detach, and bind again, effectively "rolling" along the vessel wall. This is primarily mediated by `selectins.
- **Adhesion:** Leukocytes come to a firm stop and attach securely to the `endothelium`. This firm adhesion is mediated by `integrins on the `leukocytes`interacting with their ligands on the`endothelial cells`.
- **Transmigration (Diapedesis):** Leukocytes squeeze through the intercellular junctions of the endothelium and cross the `basement membrane to enter the extravascular space. This is mediated by `PECAM-1 (CD31).

| Extravasation Phase | Primary Mediating Molecules                                                       |
| :------------------ | :-------------------------------------------------------------------------------- |
| **Rolling**         | `Selectins` (E-selectin, P-selectin, L-selectin)                                  |
| **Firm Adhesion**   | `Integrins` (LFA-1, MAC-1) on leukocytes binding to ICAM-1, VCAM-1 on endothelium |
| **Transmigration**  | `PECAM-1` (CD31)                                                                  |

> [!warning] Diagram Alert
> Step-by-step illustration of leukocyte extravasation showing margination, selectin-mediated rolling, integrin-mediated firm adhesion, and PECAM-1 mediated transmigration across the endothelium

**2. Chemotaxis**
After leaving the blood vessels, `leukocytes` migrate directly toward the site of injury along a chemical gradient, a highly targeted process known as `chemotaxis.

- **Major Chemotactic Factors:**
  - _Exogenous:_ `Bacterial products (like peptides with N-formylmethionine).
  - _Endogenous:_ `C5a (a component of the [[complement system]]), Leukotriene B4 (`LTB4), and [[Chemokines]] (e.g., IL-8).

> **Mnemonic for Chemotactic Agents:**
> **C**ute **L**ittle **I**nfants **B**ite
> **C**5a, **L**TB4, **I**L-8, **B**acterial products.

**3. Phagocytosis and Clearance**
Once the `leukocytes` reach the target, they must engulf and destroy the offending agent through [[Phagocytosis|phagocytosis]].

- **Recognition and Attachment:** The target must be recognized before it can be engulfed. This is greatly enhanced when the microbe is coated with `opsonins (such as [[IgG]] antibodies, `C3b of the `complement system`, and plasma `collectins), a process known as `opsonisation.
- **Engulfment:** Pseudopods from the `leukocyte membrane extend around the object, eventually enclosing it within a `phagosome. The `phagosome` then fuses with a lysosome to form a `phagolysosome.
- **Killing and Degradation:** The ultimate destruction of the ingested material occurs through two main mechanisms:
  - _Oxygen-dependent killing (Most potent):_ Involves a rapid oxidative burst generating `Reactive Oxygen Species` (ROS). The `myeloperoxidase (MPO) enzyme inside `neutrophils` combines hydrogen peroxide ($H_2O_2$) with chloride ions to form highly microbicidal hypochlorous acid ($HOCl$).
  - _Oxygen-independent killing:_ Utilizes substances in leukocyte granules, such as `lysozyme, `lactoferrin, `major basic protein, and `defensins, to break down microbial cell walls.

> [!warning] Diagram Alert
> The three stages of phagocytosis: Recognition/opsonisation of a microbe, engulfment forming a phagosome/phagolysosome, and intracellular microbial killing via ROS and lysosomal enzymes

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
