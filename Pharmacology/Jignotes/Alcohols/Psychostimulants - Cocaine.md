---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 560
---

# Psychostimulants - Cocaine

[[Cocaine]] is a naturally occurring alkaloid derived from the leaves of the coca shrub. Chemically, it is an ester of [[benzoic acid]] and methylecgonine. It is a unique pharmacological agent because it acts simultaneously as a potent central nervous system (CNS) stimulant and a local anesthetic. Because of its extremely high abuse potential, it is tightly regulated as a Schedule II controlled substance.

> [!warning] Diagram Alert
> Flowchart depicting the dual mechanism of action of cocaine: monoamine reuptake inhibition centrally leading to CNS stimulation, and sodium channel blockade peripherally leading to local anesthesia

### **Mechanism of Action**
The pharmacological profile of cocaine is driven by two distinct mechanisms:

1. **Monoamine Reuptake Inhibition (CNS and Peripheral Sympathomimetic Effect):**
   - Cocaine binds to and inhibits the monoamine transporters, primarily the dopamine transporter (DAT) and the norepinephrine transporter (NET).
   - This blockade prevents the presynaptic reuptake of [[Dopamine Precursor - Levodopa|dopamine]], [[norepinephrine]], and [[serotonin]], leading to an accumulation and prolonged dwell time of these neurotransmitters in the [[synaptic cleft]].
   - **Dopamine accumulation** in the [[Central Nervous System|CNS]] is primarily responsible for the intense euphoria and high addiction liability.
   - **Norepinephrine accumulation** is responsible for the peripheral sympathomimetic effects (e.g., vasoconstriction, [[tachycardia]]).
2. **Sodium Channel Blockade (Local Anesthetic Effect):**
   - Cocaine acts as a typical ester-type local anesthetic by blocking voltage-gated sodium channels in nerve cell membranes. This prevents the generation and conduction of [[Action Potential|action potentials]], leading to local numbness.

### **Pharmacological Actions**
#### **Central Nervous System (CNS)**
- Produces intense euphoria, elevated mood, and a sense of well-being.
- Increases alertness, wakefulness, and motor activity, while decreasing the sense of fatigue.
- High doses can induce severe agitation, delirium, hallucinations, tremors, and [[seizures]].

#### **Cardiovascular System**
- Acts as a powerful sympathomimetic agent.
- Produces tachycardia and elevated [[blood pressure]].
- Causes marked vasoconstriction, which can lead to tissue ischemia.
- It is highly pro-arrhythmogenic and can cause severe [[cardiac arrhythmias]] including ventricular tachycardia and ventricular fibrillation.

#### **Ocular Effects**
- Produces mydriasis (pupillary dilation) due to alpha-adrenergic stimulation of the radial muscle of the iris. Unlike anticholinergic drugs, it does not cause cycloplegia (loss of accommodation).

### **Therapeutic Uses**
While its clinical use has largely declined due to its [[Folate#Toxicity|toxicity]] and abuse liability, cocaine has specific, niche indications:
- **Topical Anesthesia**: Used as a 1% or 4% solution for procedures involving the [[upper respiratory tract]] (e.g., nasal or sinus surgery).
- Its unique combination of **local anesthesia** and **vasoconstriction** provides a bloodless surgical field while numbing the mucosa and shrinking it to reduce bleeding.

### **Toxicity and Overdose**
Cocaine overdose typically presents as a classic **sympathomimetic toxidrome** due to massive catecholamine excess.

| System | Clinical Presentation |
| :--- | :--- |
| **Vital Signs** | Tachycardia, severe [[Systemic hypertension\|hypertension]], tachypnea, [[hyperthermia]] |
| **Neurological** | Agitation, delirium, tremors, seizures, [[coma]] |
| **Cardiovascular** | Myocardial ischemia, cardiac arrhythmias, cardiovascular collapse |
| **Physical Exam** | Mydriasis (dilated pupils), diaphoresis (sweating), increased bowel sounds |

*Note: Medical management is generally supportive and relies heavily on [[benzodiazepines]] (e.g., [[Anticonvulsants#Diazepam|diazepam]], lorazepam) to control agitation, seizures, and cardiovascular overstimulation by calming the patient and dampening the central sympathetic outflow.*

### **Dependence and Withdrawal**
Cocaine has an extremely high potential for psychological dependence and addiction. 

- **Tolerance**: Develops to the euphoric and sympathomimetic effects upon repeated use.
- **Withdrawal Syndrome**: Unlike opioids or alcohol, cocaine withdrawal is not typically characterized by life-threatening physical symptoms, but rather by a severe psychological "crash."
  - Symptoms include severe dysphoria, depression, intense drug craving, lethargy, fatigue, hypersomnolence, and [[bradycardia]].
- **Management of Dependence**: Currently, there are no FDA-approved medications specifically for cocaine use disorder. Treatment relies primarily on behavioral therapy. Experimental agents like [[topiramate]] or modafinil have been studied but remain off-label for this indication.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
