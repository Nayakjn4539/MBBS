---
status: pending
tags: []
subject: Pharmacology
topic: Antiseptics, Disinfectants And Ectoparasiticides
up: 1368
---

# Dicophane

*Note: While the provided sources briefly mention Dicophane (DDT) as an organochlorine pesticide and endocrine disruptor, detailed mechanistic and clinical information below incorporates standard medical knowledge outside the provided text, which you may want to independently verify.*

### **Dicophane ([[Medical Entomology Insecticides and Control Measures|DDT]])**

**Classification**
* Belongs to the class of **organochlorine pesticides**.
* Known chemically as **[[dichlorodiphenyltrichloroethane]]** (DDT).
* Classified historically as a topical **ectoparasiticide** and agricultural **insecticide**.

**Mechanism of Action**
* **Target:** **Voltage-gated sodium channels** in the neuronal membranes of insects (and mammals at toxic doses).
* **Action:** Prevents the normal inactivation (closure) of the **[[Ion channels and pores|sodium channels]]** after an **[[action potential]]**.
* **Result:** Causes a delayed repolarization, leading to continuous, repetitive, and spontaneous neuronal discharges. This ultimately results in tetanic muscle spasms, paralysis, and death of the parasite.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Dicophane on voltage-gated sodium channels leading to repetitive neuronal firing and parasite paralysis

**Clinical Uses**
* **Current Status:** Largely obsolete in clinical medicine due to the development of safer, less toxic alternatives (like **[[permethrin]]**), widespread **[[drug resistance]]**, and severe environmental persistence.
* **Public Health:** Still used in certain developing countries under strict regulations for vector control, particularly against the **Anopheles mosquito** to control **[[malaria]]**.

**Pharmacokinetics & Environmental Impact**
* Highly **lipid-soluble** (lipophilic), leading to profound tissue accumulation.
* Undergoes **biomagnification** and **bioaccumulation** across the food chain.
* Stored extensively in **adipose tissue** and has an extremely long biological half-life in the human body.

**Toxicity and Adverse Effects**
* **Neurological Toxicity**: Causes excessive **[[central nervous system]]** (CNS) stimulation. Acute symptoms include apprehension, agitation, tremors, ataxia, and generalized **[[seizures]]**.
* **Endocrine Disruption**: Recognized as an **endocrine disruptor**. It can mimic estrogenic activity or exhibit anti-androgenic effects, leading to reproductive and developmental abnormalities in exposed populations.
* **Hepatotoxicity**: Chronic exposure can induce hepatic microsomal enzymes and lead to parenchymal liver damage.

**Management of Poisoning**
There is no specific antidote for **organochlorine poisoning**. Management is purely supportive and symptomatic:
* **Decontamination:** Remove contaminated clothing; wash skin thoroughly with soap and water. If ingested, perform **[[gastric lavage]]** (avoid inducing emesis due to the high risk of seizures).
* **Control of Seizures**: Administer intravenous **[[Anticonvulsants#Diazepam|diazepam]]** or **lorazepam**. If seizures are refractory, **[[phenobarbitone]]** or general anesthesia may be utilized.
* **Avoid Sympathomimetics:** Avoid the use of **[[epinephrine]]** or other sympathomimetics, as organochlorines sensitize the myocardium, increasing the risk of fatal **[[cardiac arrhythmias]]**.

**Mnemonic**
To easily remember the key features of **DDT** (**Dicophane**):
**DDT**
* **D** - **Delayed sodium channel closure** (Mechanism of action)
* **D** - **Disruptor of endocrines** (Major long-term toxicity)
* **T** - **Tremors & Tetany** (Major acute CNS toxicity symptoms)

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
