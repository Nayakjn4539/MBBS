---
status: pending
tags: []
subject: Pharmacology
topic: Histamine And Histaminics
up: 118
---

### Pharmacological Actions of [[Histamine]]

Histamine exerts its diverse physiological and pharmacological effects by binding to four specific [[G Proteins|G protein-coupled receptors]] (GPCRs), designated as H1 receptors, H2 receptors, H3 receptors, and H4 receptors. 

#### 1. Cardiovascular System
The actions on the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] are prominent and mediated by both H1 receptors and H2 receptors.

*   **Blood Vessels:** Histamine causes marked vasodilation of smaller [[blood vessels]] (arterioles and precapillary sphincters) and lowers systemic blood pressure by reducing [[peripheral resistance]]. Activation of H1 receptors on the vascular endothelium stimulates the production of [[nitric oxide]] (NO), causing rapid and short-lived vasodilation. Activation of H2 receptors on vascular smooth muscle stimulates the cAMP pathway, causing slower but sustained vasodilation.
*   **Capillary Permeability:** It intensely increases capillary permeability and postcapillary venule permeability, which leads to the exudation of plasma fluid and proteins into the extracellular space, causing [[edema]].
*   **Heart:** Histamine exhibits a direct positive chronotropic effect (increases heart rate) primarily via H2 receptors, which hasten diastolic depolarization in the sinoatrial node. It also has a positive inotropic effect (increases cardiac contractility) mediated by both H1 receptors and H2 receptors. Furthermore, it slows atrioventricular (AV) conduction mainly through H1 receptors.
*   **Histamine Shock:** Large doses or massive release (e.g., during systemic anaphylaxis) cause profound, progressive [[Postural Hypotension|hypotension]] and [[shock]] due to widespread vasodilation and massive escape of plasma from the circulation.

#### 2. The Triple Response of Lewis
When injected intradermally, histamine evokes a classic localized reaction known as the triple response of Lewis.
1.  **Red spot (Flush):** Immediate localized redness due to intense direct capillary dilatation.
2.  **Wheal:** Localized edema and swelling appearing within minutes due to increased capillary permeability.
3.  **Flare:** An irregular red halo surrounding the wheal, caused by arteriolar dilatation mediated by an [[axon reflex]] that stimulates adjacent sensory nerve endings.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of Histamine-induced Triple Response of Lewis (Red spot, Wheal, Flare)

#### 3. Visceral Smooth Muscle
Histamine generally contracts non-vascular smooth muscle, primarily mediated by H1 receptors.
*   **Respiratory Tract:** Causes intense bronchoconstriction. Patients with [[bronchial asthma]] and guinea pigs are highly sensitive to this effect.
*   **Gastrointestinal Tract:** Large doses cause increased intestinal contractions, leading to abdominal cramps and colic.
*   **Uterus:** The human uterus is relatively insensitive and not significantly affected, although responses can vary widely among different mammalian species.

#### 4. Glandular Secretions (Gastric Secretion)
Histamine plays a dominant physiological role in regulating gastric acid secretion.
*   It acts directly on H2 receptors located on the [[parietal cells]] of the gastric mucosa.
*   This activation triggers the cAMP-dependent pathway, leading to the activation of the proton pump (H+/K+ ATPase), which massively increases the secretion of [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl) and [[pepsin]].

#### 5. Sensory Nerve Endings
Histamine acts as an afferent transmitter. 
*   It vigorously stimulates sensory nerve endings. In the [[epidermis]], it causes intense itch (pruritus), and in the deeper dermis, it evokes pain.

#### 6. Central Nervous System (CNS)
Histamine does not readily cross the Blood-Brain Barrier. However, as an endogenous CNS neurotransmitter originating from the tuberomammillary nucleus of the [[Adrenal Gland\|hypothalamus]], it has both stimulatory and inhibitory functions.
*   **Stimulatory functions:** Maintains wakefulness, enhances cognition, regulates body temperature, and influences nociception (via H1 receptors).
*   **Inhibitory functions:** Suppresses appetite and modulates stress-induced excitation.

#### 7. Autonomic Ganglia and Adrenal Medulla
Histamine can stimulate autonomic ganglia and the [[adrenal medulla]], resulting in the release of adrenaline ([[epinephrine]]). This can occasionally cause a secondary rise in [[blood pressure]] following the initial hypotension.

#### 8. Immune System & Inflammatory Response
*   Mediates allergic reactions and [[inflammation]] (via H1 receptors).
*   Promotes the expression of adhesion molecules on the vascular endothelium to sequester leukocytes.
*   Activation of H4 receptors located on [[Neutrophil Structure and Function|eosinophils]] and mast cells induces cellular shape changes, chemotaxis, and the secretion of proinflammatory cytokines.

---

### Summary of Histamine Receptors

| Receptor Type | Primary Locations | Major Pharmacological Effects |
| :--- | :--- | :--- |
| **H1 receptors** | Smooth muscle, vascular endothelium, [[Central Nervous System\|CNS]], sensory nerves | Bronchoconstriction, vasodilation (via NO), increased capillary permeability, itch, pain, wakefulness. |
| **H2 receptors** | Gastric parietal cells, [[cardiac muscle]], vascular smooth muscle, CNS | Gastric acid secretion, positive chronotropy and inotropy, sustained vasodilation. |
| **H3 receptors** | CNS (pre- and postsynaptic) | Acts as an autoreceptor/heteroreceptor, inhibiting the release of histamine and other neurotransmitters. |
| **H4 receptors** | Cells of hematopoietic origin (eosinophils, mast cells) | Chemotaxis, cytokine secretion, immune system regulation. |

---

### Mnemonic for Pharmacological Actions of Histamine
**H I S T A M I N E**
*   **H**Cl secretion significantly increased (parietal cells, H2)
*   **I**tching and pain (sensory nerve endings)
*   **S**mooth muscle contraction (bronchi & intestines, H1)
*   **T**achycardia & **T**riple response of Lewis
*   **A**drenal medulla stimulation (releases adrenaline)
*   **M**embrane permeability increased (capillaries $\rightarrow$ edema)
*   **I**nflammation & Immediate hypersensitivity
*   **N**ervous system arousal (wakefulness, suppresses appetite)
*   **E**ndothelial relaxation (vasodilation $\rightarrow$ fall in blood pressure)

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
