---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1178
---

# Dihydroartemisinin

### Dihydroartemisinin (DHA)

**Overview**
Dihydroartemisinin (DHA) is a potent, fast-acting semisynthetic derivative of artemisinin. It is clinically significant both as a primary antimalarial drug and as the principal active metabolite of other widely used artemisinin derivatives, such as [[artesunate]] and [[artemether]]. It is a cornerstone of modern malaria treatment, specifically formulated to target the asexual blood stages of the [[Plasmodium]] parasite.

### Mechanism of Action
Dihydroartemisinin exerts a rapid and highly lethal effect on the parasite through a unique mechanism targeting the intracellular environment:
*   **Activation by Heme:** Within the highly acidic digestive vacuole of the parasite, the drug interacts with intraparasitic [[heme]] (a byproduct of host hemoglobin digestion).
*   **Free Radical Generation:** This interaction cleaves the crucial endoperoxide bridge in the DHA molecule, generating highly reactive free radicals.
*   **Cellular Damage:** These free radicals promiscuously alkylate and oxidize various parasite macromolecules (proteins and lipids), causing fatal damage to the [[endoplasmic reticulum]] and leading to parasite lysis.
*   **Targeting Pf ATP6:** There is evidence that artemisinin-generated free radicals specifically inactivate the plasmodial sarcoplasmic-endoplasmic calcium ATPase, known as Pf ATP6.

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of Artesunate/Artemether to Dihydroartemisinin, followed by heme-mediated cleavage of the endoperoxide bridge and subsequent free radical damage to parasite cells

### Antimalarial Spectrum and Activity
*   **Potent Blood Schizonticide:** DHA provides a massive and rapid reduction in the parasite burden (a 4-log10 reduction in the parasite population for each 48-hour cycle of invasion and replication).
*   **Efficacy:** Highly effective against the asexual erythrocytic stages of multi-drug resistant [[Malaria|Plasmodium falciparum]] and Plasmodium vivax. 
*   **Gametocytocidal Effect:** It sharply decreases gametocyte carriage, which significantly curtails the onward transmission of the parasite to the mosquito vector.
*   *Limitation:* It has **no activity** against the primary or latent liver stages (hypnozoites) of the parasite; therefore, it cannot independently prevent relapses in Plasmodium vivax or Plasmodium ovale infections.

### Pharmacokinetics
*   **Route of Administration:** Formulated primarily for oral administration. 
*   **Metabolism of Prodrugs:** When artesunate (oral, IV, IM, or rectal) or artemether (oral or IM) are administered, they are extensively and rapidly metabolized into the active metabolite dihydroartemisinin. 
*   **Half-Life:** DHA has a very short plasma elimination half-life of approximately **1 to 2 hours**. 
*   **Metabolism:** Metabolized in the liver; with repeated dosing, artemisinins can induce their own CYP-mediated metabolism (primarily via CYP2B6 and CYP3A4).

### Therapeutic Uses
Because of its short half-life, monotherapy with dihydroartemisinin requires extended courses (7 days or more) to prevent recrudescence. To combat this and prevent the emergence of resistance, it is exclusively utilized as part of an Artemisinin-based combination therapy (ACT).

**1. Dihydroartemisinin-Piperaquine (ACT)**
*   **Combination Rationale:** The rapid-acting DHA rapidly clears the parasite bulk, while the long-acting partner drug ([[piperaquine]]) eliminates residual parasites. This permits a short, convenient 3-day treatment course.
*   **Prophylactic benefit:** The piperaquine component has a prolonged post-treatment prophylactic effect (lasting up to 6 weeks), which protects against recurrent parasitemias in high-transmission settings.
*   **Indications:** Used for the treatment of uncomplicated Plasmodium falciparum malaria and CQ-resistant Plasmodium vivax. 

### Adverse Effects and Toxicity
Dihydroartemisinin and its related compounds are generally safe and exceptionally well-tolerated.
*   **Common/Mild Effects:** Nausea, vomiting, abdominal pain, itching, and drug fever.
*   **Hematological Effects:** Transient reticulopenia, leukopenia, and occasional delayed hemolysis.
*   **Neurotoxicity:** While high doses have caused selective brain stem neurotoxicity in animal models (auditory/balance nuclei), clinically significant neurotoxicity has not been reported in humans.
*   **Cardiac Considerations:** Caution is advised when combined with drugs that prolong the Q-T interval (e.g., antiarrhythmics, tricyclic antidepressants) due to a potential increased risk of cardiac conduction defects.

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
