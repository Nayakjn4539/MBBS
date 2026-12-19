---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1194
---

# Alkaloid Amoebicides

*Please note that while the provided sources establish the classification of antiamoebic drugs and note the cumulative properties of emetine, detailed pharmacological information regarding alkaloid amoebicides is drawn from outside the given sources. You may want to independently verify that information.*


## Overview
Alkaloid amoebicides are a group of systemic amoebicides historically used in the management of severe tissue [[amoebiasis]] caused by the protozoan parasite [[Entamoeba histolytica]]. Therapeutic agents for [[amebiasis]] are broadly classified into luminal, systemic, or mixed amebicides based on their site of action. Alkaloid agents fall strictly into the category of **systemic (tissue) amoebicides**, meaning they are effective against amoebae invading the intestinal wall and the liver, but are largely ineffective against cysts residing within the bowel lumen. 

Because of their extremely narrow therapeutic index and severe toxicity, they have been almost entirely replaced in modern clinical practice by safer [[nitroimidazoles]] (such as [[metronidazole]] and [[tinidazole]]).

## Examples of Alkaloid Amoebicides
1. **[[Emetine]]**: A naturally occurring alkaloid derived from the ipecacuanha root (*Cephaelis ipecacuanha*).
2. **[[Dehydroemetine]]**: A synthetic derivative of emetine that is equally effective but significantly less toxic.

## Mechanism of Action
Alkaloid amoebicides exert a direct lethal effect on the trophozoites of Entamoeba histolytica. 
* **Protein synthesis inhibition**: They irreversibly block protein synthesis in parasitic cells. 
* **Translocation blockade**: They bind to the 40S ribosomal subunit of the parasite and prevent the translocation of the peptidyl-tRNA from the A-site to the P-site, thereby arresting the elongation of the polypeptide chain.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Emetine at the parasitic ribosomal level, showing the blockade of peptidyl-tRNA translocation and subsequent cell death

## Pharmacokinetics
* **Route of Administration**: Given *exclusively* via deep intramuscular injection (IM) or subcutaneous injection (SC). Oral administration is strictly avoided because these drugs are highly potent emetics and cause severe gastrointestinal irritation leading to immediate vomiting. Intravenous (IV) administration is absolutely contraindicated due to the high risk of fatal [[cardiac arrhythmias]].
* **Distribution and Accumulation**: Once absorbed, these drugs are widely distributed but tend to concentrate and accumulate heavily in tissues such as the liver, kidney, spleen, and lungs. If the elimination of the drug is slow, repeated administration results in severe tissue accumulation and toxicity.
* **Excretion**: They are excreted via the kidneys extremely slowly. Complete elimination of a single dose may take several weeks, contributing to high cumulative toxicity.

## Clinical Uses
Today, the clinical use of emetine and dehydroemetine is largely considered obsolete. However, they may be reserved as second-line or salvage therapy in specific scenarios:
* Severe, refractory [[amoebic liver abscess]] where metronidazole is ineffective or completely contraindicated.
* Acute, fulminating amoebic dysentery that is not responding to standard mixed amoebicides.
* *Note:* Whenever these drugs are used, they must be followed by a luminal amoebicide (e.g., [[Dilozanide furoate#Diloxanide Furoate|diloxanide furoate]] or [[paromomycin]]) to eradicate the surviving intestinal cysts and prevent relapse.

## Adverse Effects
The clinical utility of these drugs is severely limited by their profound toxicity profile. 

* **Cardiotoxicity (Most dangerous)**: They exert a direct toxic effect on the myocardium. Manifestations include [[tachycardia]], [[Postural Hypotension|hypotension]], [[myocarditis]], and significant electrocardiogram (ECG) changes (e.g., T-wave inversion, prolonged QT interval, widened QRS complex). 
* **Gastrointestinal**: Severe nausea, vomiting, and severe [[Epidemiology & control of acute diarrheal disease|diarrhea]] (which can be difficult to distinguish from the symptoms of amoebic dysentery itself).
* **Neuromuscular**: General muscle weakness, aching, stiffness, and extreme myalgia. 
* **Local reactions**: Pain, tenderness, and [[tissue necrosis]] at the injection site.

### Easy to Remember Mnemonic for Emetine Toxicity
**EMETINE**
* **E** - Emetic action (severe nausea/vomiting)
* **M** - Myocarditis and Myalgia
* **E** - [[Hyperkalemia#ECG Changes|ECG changes]] (T-wave inversion)
* **T** - Tissue accumulation (highly cumulative)
* **I** - Intramuscular injection (IV is fatal)
* **N** - Neuromuscular weakness
* **E** - Excreted extremely slowly 

## Emetine vs. Dehydroemetine

| Feature | Emetine | Dehydroemetine |
| :--- | :--- | :--- |
| **Origin** | Natural alkaloid | Synthetic derivative |
| **Efficacy** | Highly effective against tissue trophozoites | Equally effective as emetine |
| **Toxicity** | Very high (severe cardiotoxicity) | Relatively lower than emetine |
| **Tissue Accumulation** | Extremely high | Less tissue accumulation |
| **Excretion** | Very slow (weeks) | Relatively faster |
| **Clinical Preference** | Rarely used today | Preferred over emetine if an alkaloid is absolutely required |

## Contraindications
Due to their profound toxicity, alkaloid amoebicides are strictly contraindicated in patients with:
1. Pre-existing cardiac disease or [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
2. Renal disease or hepatic impairment (due to accumulation risks).
3. Neuromuscular disorders.
4. Pregnant women and young children.
5. Patients concurrently receiving other cardiotoxic medications.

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
