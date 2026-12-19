---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1533
---

# Neher and Sakmanns patch clamp technique

### Patch Clamp Technique

The `patch clamp technique` is a revolutionary electrophysiological method developed by German scientists Erwin Neher and `Bert Sakmann. This technique conclusively proved the existence and function of individual `ion channels in the [[cell membrane]], earning the two scientists the 1991 `Nobel Prize in Physiology or Medicine.

#### Basic Principle and Setup

The technique allows researchers to measure minute electrical currents flowing through a single `ion channel protein.

- A specially shaped glass pipette (or `micropipette), filled with an appropriate intracellular or extracellular solution, is placed directly against the surface of a target `cell membrane`.
- Gentle suction is applied to the `micropipette`, creating a tight, high-resistance seal between the glass tip and the `cell membrane`.
- This seal electrically isolates a tiny "patch" of the membrane.
- Ideally, the isolated patch is small enough to contain only one or a few `ion channels` of a single type.
- An `amplifier connected to an electrode inside the pipette records the tiny electrical current that passes through the channel when it transitions between closed and open states.

> [!warning] Diagram Alert
> Illustration of the patch clamp setup showing a micropipette applying suction to a cell membrane, isolating a single ion channel, with a progression showing the formation of cell-attached, inside-out, and whole-cell configurations

#### Recording Configurations

Depending on the specific research question, the patch clamp can be manipulated into different recording configurations by altering the mechanical pull or suction.

| Configuration Type      | Description                                                                                                                                               | Primary Use                                                                                                                            |
| :---------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| **Cell-attached patch** | The patch of membrane remains fully intact and attached to the living cell.                                                                               | Records single-channel activity in its normal physiological state without disrupting the cell interior.                                |
| **Inside-out patch**    | The membrane patch sealed to the pipette is pulled loose from the cell, exposing the intracellular surface to the outside bath solution.                  | Allows the study of how intracellular molecules, secondary messengers, and chemical gradients affect the `ion channel characteristics. |
| **Whole-cell patch**    | A brief pulse of suction ruptures the membrane patch inside the pipette seal, giving the electrode direct access to the interior (cytoplasm) of the cell. | Records macroscopic ionic currents flowing across the entire `cell membrane` simultaneously.                                           |

> **Mnemonic:** To remember the three main patch clamp configurations, remember **CWI** (like **C**ells **W**ant **I**ons):
>
> - **C**ell-attached
> - **W**hole-cell
> - **I**nside-out

#### Key Observations from Patch Clamping

- **Stochastic Behavior:** Patch recordings reveal that many `ion channels` flip open and closed repeatedly in a random (stochastic) manner.
- **All-or-None Pulses:** When a channel opens, the current flows in discrete, step-like, all-or-none pulses of fixed amplitude.
- **Probability and Current:** Changes in the transmembrane voltage or chemical gradients can alter both the probability that an `ion channel` will open and the amplitude of the current passing through it.

#### Clinical and Pharmacological Significance

The `patch clamp technique` is a fundamental tool for medical research and pharmacology:

1.  **Understanding Channelopathies:** It has been critical in discovering how defective regulation or mutation of `ion channels` underlies a host of diseases, including [[diabetes mellitus]] and [[cystic fibrosis]].
2.  **Drug Development:** It is widely used to study the exact mechanisms of action of pharmacological `drugs that either utilize or block specific `ion channels`, such as [[calcium channel blockers]] and `potassium channel blockers.
3.  **Studying Basic Physiology:** It remains an essential tool for scientists investigating the activity, behavior, and kinetics of `ion channels` in excitable tissues like neurons and myocardial cells.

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
