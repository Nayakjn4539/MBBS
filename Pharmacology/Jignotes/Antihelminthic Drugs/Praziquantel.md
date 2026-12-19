---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1225
---

# Praziquantel

Praziquantel is a highly effective, broad-spectrum antihelminthic agent utilized primarily for the eradication of trematode infections (flukes) and cestode infections (tapeworms). It is notably inactive against nematodes (roundworms). 

#### Mechanism of Action
*   **Target Pathway:** Praziquantel acts by rapidly increasing the permeability of the [[cell membrane]] of susceptible parasites to calcium ions. 
*   **Resulting Effect:** This massive leakage of intracellular calcium triggers massive muscle contraction, resulting in the spastic paralysis of the worm. 
*   **Expulsion:** Due to the paralysis, tapeworms lose their grip on the [[intestinal mucosa]] and are dislodged, while flukes and schistosomes are dislodged from tissues and veins, making them susceptible to the host's immune system or expulsion via the feces.
*   **Spectrum Efficacy:** It destroys both adult and juvenile/larval stages of susceptible tapeworms.

> [!warning] Diagram Alert
> Flowchart illustrating Praziquantel mechanism of action: Praziquantel binding -> Increased cell membrane permeability to Calcium -> Intracellular Calcium influx -> Muscle contracture -> Spastic paralysis -> Parasite dislodgement and death

#### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Rapidly absorbed after oral administration (~80% bioavailability). Taking the drug with food (specifically a high-carbohydrate meal or fatty meal) significantly increases its absorption and bioavailability. |
| **Distribution** | Highly bound to [[plasma proteins]] (80–85%). It effectively crosses the [[Blood-Brain Barrier\|blood-brain barrier]] and achieves therapeutic concentrations in the brain and [[cerebrospinal fluid]]. |
| **Metabolism** | Undergoes extensive first-pass metabolism in the liver (primarily hydroxylation). Severe hepatic disease prolongs the drug's half-life, necessitating dosage adjustments. |
| **Excretion** | Inactive metabolites are excreted primarily in the urine, with a negligible amount of unchanged drug excreted. The plasma half-life is remarkably short (0.8–1.5 hours). |

#### Therapeutic Uses and Dosages
Praziquantel is the drug of choice for a majority of flatworm infections:
*   **[[Schistosomiasis]]**: Drug of choice against all *Schistosoma* species that infect humans. Typically given as a single 40 mg/kg dose or three 20 mg/kg doses spaced 4-6 hours apart, yielding a 70–95% cure rate.
*   **Cestode infections (Tapeworms)**: Highly effective against *[[Taenia saginata]]*, *[[Taenia solium]]*, *[[Diphyllobothrium latum]]*, and *[[Hymenolepis nana]]*. Administered as a single oral dose (10–25 mg/kg). Heavy *H. nana* infestations may require retreatment after 7-10 days. 
*   **Other Trematode infections**: Effective against liver flukes (*[[Clonorchis sinensis]]*, *Opisthorchis viverrini*), intestinal flukes (*[[Fasciolopsis buski]]*), and lung flukes (*[[Paragonimus westermani]]*). 
    *   *Note on Resistance:* The liver fluke *[[Fasciola hepatica]]* is inherently resistant to praziquantel and must be treated with triclabendazole.
*   **[[Neurocysticercosis]]**: Used as a secondary alternative to [[albendazole]]. Dosage is higher (50 mg/kg daily in 3 divided doses for 15–30 days) to kill larvae lodged in the [[central nervous system]].

#### Adverse Effects
*   **Direct Drug Effects:** Tastes bitter and can cause nausea, abdominal discomfort, dizziness, malaise, drowsiness, and headache shortly after administration. Patients are advised to avoid driving or tasks requiring mental alertness.
*   **Parasite-Killing Reactions:** As the parasites die and release antigens, patients may experience indirect inflammatory reactions such as [[fever]], pruritus, [[urticaria]], rashes, arthralgia, myalgia, and transient [[Pulmonary Eosinophilia|eosinophilia]].
*   **CNS Complications:** When treating neurocysticercosis, the host inflammatory response against dying cysts in the brain can provoke meningismus, [[seizures]], and cerebrospinal fluid pleocytosis. These delayed reactions typically require management with [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] and [[anticonvulsants]].

#### Contraindications
*   **Ocular cysticercosis**: Praziquantel is absolutely contraindicated. The destruction of the parasite in the eye triggers a severe host inflammatory response that can cause irreversible eye damage. 

#### Drug Interactions
*   **Hepatic Enzyme Inducers:** Co-administration with potent CYP450 inducers significantly decreases the bioavailability and plasma levels of praziquantel, potentially leading to therapeutic failure. 
    *   *Mnemonic to remember Enzyme Inducers that lower Praziquantel levels:* **C**an't **P**rescribe **R**emedy **D**irectly -> **C**arbamazepine, **P**henytoin, **R**ifampin, **D**examethasone. (This interaction is especially problematic in neurocysticercosis, as patients are often taking [[phenytoin]] or [[carbamazepine]] for seizures, and [[dexamethasone]] to reduce inflammation).
*   **Hepatic Enzyme Inhibitors:** Drugs like [[cimetidine]] inhibit CYP enzymes, decreasing praziquantel clearance and thereby increasing its plasma levels.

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
