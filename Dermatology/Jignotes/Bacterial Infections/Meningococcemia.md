---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 58
---

# Meningococcemia

### **Etiology and Pathogenesis**

Meningococcemia is an acute, potentially life-threatening systemic infection caused by the bacterium [[Neisseria meningitidis]]. 

*   **Microbiology:** It is a fastidious, Gram-negative diplococcus. 
*   **Virulence Factors:** The bacterium possesses a polysaccharide capsule that dictates its virulence and is utilized for serotyping.
*   **Reservoir:** The human nasopharynx is the sole known reservoir for this pathogen. 
*   **Epidemiology:** Asymptomatic carriage is common, with carriage rates in the general population estimated to be between 5% and 10%.

### **Clinical Features**

The presentation of acute meningococcemia is sudden and rapidly progressive. Patients typically present with profound systemic toxicity and distinct neurological and cutaneous signs. 

*   **Systemic Symptoms:** [[Fever]], chills, and [[Postural Hypotension|hypotension]].
*   **Neurological Signs:** Symptoms of meningitis, particularly neck rigidity.
*   **Mucosal Involvement:** Lesions may affect the oral and conjunctival mucous membranes.

### **Cutaneous Manifestations**

Skin findings are paramount in the early clinical recognition of meningococcemia. Rashes evolve rapidly and require immediate attention.

*   **Early/Transient Rash:** Occasionally, a transient, blanchable, morbilliform eruption may be the only initial cutaneous finding.
*   **Classic Petechial Eruption:** Occurs in 50% to 66% of patients. It is classically a non-blanching petechial rash when pressed with a glass slide. 
*   **Distribution:** Most frequently located on the trunk and lower extremities, but acral petechiae (including the eyelids) are also notably present.
*   **Progression:** The rash frequently progresses to extensive [[Hemorrhagic Disorders|ecchymoses]], bullous hemorrhagic lesions, and ultimately ischemic necrosis. 
*   **Pathognomonic Lesions:** Angular infarctive lesions featuring an erythematous rim and a "gun-metal gray interior" are highly characteristic of meningococcal sepsis.
*   **Severe Complications:** Severe progression can result in purpura fulminans, leading to devastating tissue loss.

> [!warning] Diagram Alert
> flowchart showing the progression of meningococcemia from asymptomatic nasopharyngeal carriage to systemic bacteremia, petechial rash, and end-stage purpura fulminans

### **Clinical Summary Table**

| System / Category | Key Clinical Findings |
| :--- | :--- |
| **Systemic/Vitals** | High fever, chills, profound hypotension / shock |
| **Neurological** | Neck rigidity, altered mental status (signs of meningitis) |
| **Dermatological** | Non-blanching petechiae, angular infarctive lesions with gun-metal gray centers, bullae, ischemic necrosis |
| **Mucosal** | Conjunctival and oral mucous membrane involvement |

### **Diagnosis**

The diagnosis is primarily clinical, driven by the acute onset of fever coupled with central nervous system symptoms (like neck rigidity) and the characteristic non-blanching petechial rash. Blood and cerebrospinal fluid cultures confirm the presence of Neisseria meningitidis.

*Mnemonic for Meningococcemia Presentation:* **MENINGO**
*   **M**eningitis signs (neck stiffness)
*   **E**cchymoses and purpura
*   **N**eisseria meningitidis
*   **I**schemic necrosis 
*   **N**on-blanching petechiae
*   **G**un-metal gray infarctive lesions
*   **O**ral and conjunctival mucosal involvement

### **Management and Treatment**

Due to the rapid deterioration associated with meningococcemia, empiric antibiotic therapy must be initiated immediately upon clinical suspicion.

**Primary Intravenous Antibiotic Therapy**
*   [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]: 2 g intravenously four times daily.
*   Penicillin G: 300,000 U/kg/day up to 24 million units (MU)/day for a duration of 7 days.
*   *Alternative Agents:* [[Dexamethasone]], cefotaxime, [[chloramphenicol]], and [[Cotrimoxazole|TMP-SMX]] can also be utilized.

**Eradication of Carrier State**
*   To clear nasal carriage after the initial course of antibiotics, patients are administered a single dose of [[ciprofloxacin]] (500 mg).

**Prophylaxis for Contacts**
*   Household members, daycare attendees, and close school contacts require prophylactic therapy. 
*   An alternative prophylactic therapy for children involves dosing every 12 hours for 2 days. 

### **Prevention**

*   A polyvalent vaccine is highly effective against serogroups A, C, Y, and W-135. 
*   Vaccination is strongly recommended for high-risk populations to prevent outbreaks and individual morbidity.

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
