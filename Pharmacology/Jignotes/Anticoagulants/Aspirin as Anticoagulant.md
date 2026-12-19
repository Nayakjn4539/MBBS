---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 708
---

# Aspirin as Anticoagulant

### [[Aspirin#Aspirin|Aspirin]] as an Antiplatelet Agent

While commonly grouped with anticoagulants in broad discussions of antithrombotic therapy, **Aspirin** (acetylsalicylic acid) is fundamentally an antiplatelet drug. It is the cornerstone of therapy for the prevention and acute management of arterial thrombosis and various [[cardiovascular diseases]].

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of aspirin showing irreversible acetylation of the COX-1 enzyme and the subsequent blockade of Thromboxane A2 synthesis in platelets

#### Mechanism of Action
*   **Irreversible Enzyme Inhibition:** Aspirin exerts its antithrombotic effect by irreversibly acetylating a serine residue in the active site of the cyclooxygenase-1 (COX-1) enzyme.
*   **Decreased TxA2 Production:** This inhibition blocks the conversion of [[arachidonic acid]] into prostaglandin H2, thereby preventing the synthesis of thromboxane A2 (TxA2). TxA2 is a potent inducer of [[Platelets|platelet aggregation]] and a potent vasoconstrictor.
*   **Duration of Action:** Because platelets are anucleate (lack a nucleus) and cannot synthesize new proteins, the inhibition of COX-1 is permanent. The antiplatelet effect lasts for the entire lifespan of the affected platelet, which is approximately **7 to 10 days**. Normal platelet aggregation only returns when a new cohort of platelets is produced by the bone marrow.

#### Pharmacokinetics and Dosing
*   **Selective Platelet Inhibition:** Low-dose oral Aspirin is highly selective for platelets due to **presystemic drug elimination** (first-pass metabolism). It effectively inhibits platelets in the portal circulation before reaching the systemic circulation and peripheral tissues. 
*   **Acute Loading Dose:** For acute arterial occlusive events (e.g., evolving [[Myocardial Infarction)\|myocardial infarction]] or [[Focal Cerebral Ischemia|ischemic stroke]]), a single loading dose of **160 to 325 mg** (often ~300 mg) is given to achieve rapid and profound (>95%) inhibition of platelet TxA2 synthesis.
*   **Maintenance Dose:** For long-term prophylaxis, a low daily dose of **50 to 100 mg** (most commonly 75 mg or 81 mg) is prescribed to minimize gastrointestinal toxicity while maintaining antiplatelet efficacy.

#### Clinical Indications
Aspirin is used extensively in both acute scenarios and for secondary prophylaxis against cardiovascular events:
1.  **Acute Coronary Syndromes (ACS):** First-line therapy administered immediately during an acute myocardial infarction (MI) or unstable angina to reduce mortality.
2.  **Stroke Management:** Used in the acute treatment of progressing ischemic stroke and transient ischemic attacks (TIAs), as well as for long-term secondary prevention.
3.  **Post-Vascular Surgery:** Prescribed to prevent [[thrombosis]] following procedures such as percutaneous coronary intervention (PCI/stenting), [[coronary artery bypass surgery]] (CABG), and carotid endarterectomy.
4.  **Stable Angina Pectoris:** Used routinely to prevent disease progression and future acute attacks.

#### Adverse Effects
The side effect profile of Aspirin is strongly dose-dependent.

| System / Category | Adverse Effects |
| :--- | :--- |
| **Gastrointestinal** | Gastrointestinal distress, [[peptic ulcers]], and [[Upper GI bleeding\|gastrointestinal bleeding]]. This is the most common reason for therapy discontinuation. |
| **Hematologic** | Increased bleeding time. May cause mild hemolysis in patients with [[Glucose-6-Phosphate dehydrogenase Deficiency\|G6PD deficiency]]. |
| **Neurological / ENT** | Dose-related salicylism presenting with [[tinnitus]], [[hearing loss]], dizziness, and mental confusion. |
| **Pediatric** | **Reye's syndrome** (hepatic encephalopathy and fatty liver) if given to children with viral infections (e.g., influenza, varicella). |
| **Respiratory** | Can trigger bronchospasm in susceptible individuals, leading to NSAID-exacerbated respiratory disease (NERD) or [[asthma]] attacks. |

#### Contraindications
*   **Bleeding Disorders:** Absolute contraindication in patients with [[hemophilia]], hypoprothrombinemia, [[Vitamin K#Vitamin K Deficiency|vitamin K deficiency]], or severe hepatic damage due to the profound risk of uncontrolled hemorrhage.
*   **Pregnancy:** Contraindicated in the third trimester due to the risk of premature closure of the ductus arteriosus in the fetus and prolonged antepartum/postpartum maternal hemorrhage.
*   **Children with Viral Fevers:** Should be strictly avoided to prevent Reye's syndrome.

#### Aspirin Toxicity (Overdose)
Severe intoxication with Aspirin is a medical emergency characterized by complex acid-base disturbances and neurological changes.
*   **Early Phase:** Directly stimulates the medullary respiratory center causing intense hyperpnea (hyperventilation), which leads to **[[respiratory alkalosis]]**.
*   **Late Phase:** Uncouples oxidative phosphorylation, leading to excessive heat production (hyperthermia) and lactic acid accumulation, ultimately resulting in severe **[[metabolic acidosis]]**.
*   **Symptoms:** Hyperpyrexia, convulsions, stupor, cardiovascular collapse, and coma.
*   **Management:** Administer activated charcoal/gastric lavage. Use IV **[[sodium bicarbonate]]** to correct acidosis and alkalinize the urine, which promotes the renal excretion of the acidic drug via ion trapping. 

#### Drug Interactions
*   **Synergism:** Efficacy is markedly potentiated when combined with P2Y12 receptor antagonists (e.g., [[clopidogrel]])—this is known as dual antiplatelet therapy (DAPT), commonly used after stent placement.
*   **Displacement:** Aspirin can competitively displace drugs and hormones from plasma proteins (e.g., it displaces [[thyroxine]] and [[triiodothyronine]]).

> **Mnemonic for Aspirin Side Effects & Contraindications: ASPIRIN**
> **A** - Asthma precipitation 
> **S** - Salicylism (tinnitus, vertigo)
> **P** - [[Peptic ulcer disease]] / Platelet inhibition (bleeding)
> **I** - Intestinal bleeding
> **R** - Reye's syndrome (in children)
> **I** - Idiosyncrasy / Intolerance
> **N** - Noise (tinnitus at high doses)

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
