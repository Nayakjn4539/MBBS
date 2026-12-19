---
status: pending
tags: []
subject: Anesthesia
topic: Inhalational Anesthetics
up: 115
---

# Desflurane

**Overview and Chemical Properties**
Desflurane is a highly volatile, non-flammable, fluorinated methyl ethyl ether. Structurally, it is nearly identical to isoflurane, differing only by the substitution of a single fluorine atom for a chlorine atom. This seemingly minor chemical substitution profoundly alters its physicochemical behavior, making it completely unique among the modern inhalational agents.

| Parameter | Clinical Value & Significance |
|---|---|
| **Boiling Point** | 22.8°C (73°F) at 1 atmosphere.<br> *Significance:* It practically boils at room temperature. |
| **Vapor Pressure** | 669 to 681 mm Hg at 20°C.<br> *Significance:* Dramatically higher than any other volatile agent. |
| **Blood/Gas Partition Coefficient** | 0.42 to 0.45.<br> *Significance:* Lowest blood solubility of modern agents, ensuring exceptionally rapid onset and recovery. |
| **Fat/Blood Partition Coefficient** | 27.<br> *Significance:* Highly advantageous for obese patients due to minimal drug accumulation in adipose tissue. |
| **Potency (MAC)** | 6.0% (at 30–55 years of age).<br> *Significance:* Low potency compared to isoflurane or sevoflurane, requiring higher delivery concentrations. |

**Special Vaporizer Requirements (The Tec 6 Vaporizer)**
Because desflurane boils near normal operating room temperatures, its massive evaporation causes profound cooling (latent heat of vaporization) which would freeze a conventional variable-bypass vaporizer and render output uncontrollable. 
*   **Mechanism:** Desflurane must be administered via a specially designed, electromechanically coupled, dual-gas blender (e.g., Tec 6). 
*   **Heating and Pressurization:** The liquid anesthetic sump is electrically heated to 39°C to create a pressurized vapor environment of 2 atmospheres (1500 mm Hg). Pure desflurane vapor is then injected and metered into the fresh gas flow.
*   **High Altitude Adjustments:** Unlike conventional variable-bypass vaporizers, the Tec 6 does not automatically compensate for changes in barometric pressure. Because decreased ambient pressure at high altitudes lowers the partial pressure of the agent, the anesthesiologist must manually dial up the concentration to achieve the desired clinical depth.

**Pharmacokinetics (Uptake, Distribution, and Emergence)**
Desflurane has a blood/gas partition coefficient (0.42) that is even lower than that of nitrous oxide (0.46). 
*   **Rapid Equilibration:** Because it is highly insoluble in the blood, the alveolar concentration rapidly equilibrates with the inspired concentration.
*   **Swift Emergence:** Wake-up times are approximately 50% faster than those observed following isoflurane anesthesia. This provides tighter control over anesthetic depth and allows immediate neurological assessment postoperatively.

**Systemic Organ Effects**
*Cardiovascular System*
*   **Baseline Effects:** Similar to isoflurane, desflurane causes a dose-dependent decline in systemic vascular resistance (SVR), leading to a drop in mean arterial pressure, while cardiac output remains relatively preserved.
*   **The Tachycardia Phenomenon:** Abrupt and rapid increases in the inspired concentration of desflurane (e.g., from 4% to 8% within 1 minute) trigger profound sympathetic nervous system stimulation. This paradoxically causes transient but potentially severe tachycardia, hypertension, and elevated plasma catecholamine levels. This hyperdynamic response can be effectively attenuated with concurrent administration of fentanyl, esmolol, or clonidine.

*Respiratory System*
*   **Airway Irritability:** Desflurane is extremely pungent and irritating to the respiratory mucosa. 
*   **Inhalation Induction:** It is a notoriously poor choice for mask induction (especially in children or asthmatics) because it triggers salivation, breath-holding, coughing, and severe laryngospasm.
*   **Ventilatory Drive:** It decreases tidal volume and increases respiratory rate, resulting in a net decrease in alveolar ventilation and a rise in resting PaCO2. It significantly blunts the ventilatory responses to both hypoxia and hypercapnia.

*Central Nervous System*
*   **Hemodynamics:** At concentrations greater than 1 MAC, desflurane acts as a direct cerebral vasodilator, increasing cerebral blood flow (CBF), cerebral blood volume, and intracranial pressure (ICP). 
*   **Metabolism:** It markedly reduces the cerebral metabolic rate of oxygen (CMRO2). The cerebral vasculature retains its responsiveness to CO2, meaning hyperventilation can successfully offset the rise in ICP.
*   **Electrical Activity:** High inhaled concentrations lead to EEG slowing and eventually burst suppression. 

*Hepatic and Renal Systems*
*   **Hepatic:** Hepatic oxygen delivery is well maintained and routine liver function tests are unaffected. The risk of immune-mediated anesthetic hepatitis is virtually non-existent.
*   **Renal:** While a drop in cardiac output will cause a dose-dependent decrease in renal blood flow and glomerular filtration rate (GFR), desflurane lacks any direct nephrotoxic effects. 

**Metabolism, Toxicity, and Environmental Impact**
*   **Minimal Biotransformation:** Desflurane undergoes the least metabolism of all current volatile anesthetics (less than 0.02% to 0.1%). Because of this, it produces absolutely no inorganic fluoride ions, eliminating concerns regarding fluoride-induced nephrotoxicity.
*   **Carbon Monoxide Production:** When exposed to completely desiccated (dried out) carbon dioxide absorbents—especially barium hydroxide and soda lime—desflurane undergoes degradation to produce the *highest* levels of Carbon Monoxide (CO) among all volatile agents. This can lead to silent intraoperative carboxyhemoglobinemia.
*   **Greenhouse Gas:** Desflurane possesses the highest global warming potential (GWP) and atmospheric longevity among standard anesthetics, making it a significant environmental pollutant. 

**Clinical Summary & Mnemonics**

*Mnemonic for Desflurane's Clinical Indications:* **O.P.E.R.A.**
*   **O**besity (Low fat solubility prevents accumulation).
*   **P**rolonged surgeries (Negligible metabolism means no toxic buildup over time).
*   **E**lderly patients (Rapid clearance provides predictable awakening).
*   **R**enal / Liver disease (Safest profile as it yields no nephrotoxic fluorides or hepatotoxic metabolites).
*   **A**mbulatory / Day-care surgery (Provides the fastest track to discharge due to rapid emergence).

*Mnemonic for Desflurane's Adverse Characteristics:* **C.O.U.G.H.S.**
*   **C**arbon monoxide (Highest production with dry soda lime).
*   **O**dor is highly pungent and ethereal.
*   **U**pper airway irritability (Laryngospasm, breath-holding).
*   **G**reenhouse gas (Highest global warming potential).
*   **H**eart rate spikes (Sympathetic surge when concentration is increased rapidly).
*   **S**pecial vaporizer required (Tec 6, heated and pressurized).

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
