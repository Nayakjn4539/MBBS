---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1314
---

# Thalidomide

Thalidomide belongs to a class of medications known as immunomodulatory imide drugs (IMiDs), which are characterized by a unique CO-NH-CO chemical structure. Originally notorious for its severe teratogenicity, it has been successfully repurposed in modern oncology and dermatology due to its potent anti-myeloma, anti-angiogenic, and immunomodulatory properties. 

#### Mechanism of Action

Thalidomide functions through multiple diverse mechanisms, acting primarily as a "molecular glue" that induces targeted protein degradation.

*   **Targeted Protein Degradation:** Thalidomide binds to cereblon (CRBN), which is a key component of the cullin-RING E3 ubiquitin ligase complex. This binding recruits specific disease-relevant proteins, primarily the Ikaros zinc finger family transcription factors (IKZF1 and IKZF3), tagging them for ubiquitination and subsequent proteasomal degradation.
*   **Direct Anti-Tumor Effects:** The degradation of IKZF transcription factors leads to G1 growth arrest and [[apoptosis]] of [[multiple myeloma]] cells. It disrupts the anti-apoptotic effects of BCL2 family members, blocks NF-κB signaling, and reduces the production of [[Cytokines|interleukin-6]] (IL-6).
*   **Microenvironment Modulation (Anti-Adhesion):** It inhibits the adhesion of multiple myeloma cells to bone marrow stromal cells, an effect partially driven by reduced IL-6 release.
*   **Anti-Angiogenesis:** It decreases tumor [[angiogenesis]] by inhibiting the production and release of essential cytokines and growth factors required for new blood vessel formation.
*   **Immune Enhancement:** It stimulates T-cells to produce higher levels of interleukin-2 (IL-2) and interferon-gamma (IFN-γ). This cytokine surge significantly increases the production and cytotoxic functionality of [[natural killer cells]] (NK cells).

> [!warning] Diagram Alert
> flowchart showing thalidomide binding to cereblon e3 ubiquitin ligase complex causing ubiquitination and degradation of ikzf transcription factors leading to multiple myeloma cell apoptosis and immune modulation

#### Clinical Indications

| Category | Specific Indications |
| :--- | :--- |
| **Oncology** | • Multiple myeloma (Often replaced by its less toxic, more potent derivative, [[lenalidomide]]). |
| **Infectious Disease / Dermatology** | • [[Leprosy\|Erythema nodosum leprosum]] (a severe inflammatory complication of [[leprosy]]). |
| **Off-Label Uses** | • Prurigo nodularis.<br>• Cutaneous lupus erythematosus.<br>• Behçet disease. |

#### Adverse Effects and Toxicity

While effective, thalidomide has a very narrow therapeutic window and is associated with severe toxicities. 

*   **Teratogenicity:** Causes severe, life-threatening birth defects, most notably phocomelia (severe limb deformities).
*   **Neurological Toxicity:** Peripheral sensory neuropathy is the most serious dose-limiting and time-dependent toxicity, occurring in 10% to 30% of patients. It presents as asymmetrical, painful paresthesia and sensory loss, primarily affecting the toes and feet. Symptoms also include muscle cramps and weakness. **Important:** The sensory loss may be irreversible even after the drug is discontinued. 
*   **Central Nervous System Effects:** Common adverse effects include [[sedation]] and [[constipation]], which are generally well tolerated at doses below 200 mg daily.

#### Important Drug Interactions

*   **CNS Depressants:** Enhances the sedative effects of alcohol, [[barbiturates]], and the catatonic effects of [[chlorpromazine]].
*   **CNS Stimulants:** The depressive effects of thalidomide can be counteracted by CNS stimulants such as methamphetamine and methylphenidate.
*   **Neurotoxic Agents:** Extreme caution is required when co-administering with other drugs that cause [[Inherited Peripheral Neuropathy|peripheral neuropathy]] (e.g., [[vinca alkaloids]], [[bortezomib]]) or in patients with preexisting neuropathies like diabetic neuropathy.

#### Mnemonic for Thalidomide's Profile

**T H A L I D O M I D E**
**T**eratogenic (phocomelia)
**H**inders angiogenesis
**A**nti-myeloma
**L**eprosy reaction treatment (Erythema nodosum leprosum)
**I**MiD (immunomodulatory imide drug)
**D**eep sedation
**O**bstipation (constipation)
**M**olecular glue (binds cereblon)
**I**KZF degradation (destroys transcription factors)
**D**amages nerves (peripheral sensory neuropathy)
**E**nhances natural killer cells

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
