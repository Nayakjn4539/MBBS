---
status: pending
tags: []
subject: Forensic Medicine
topic: Medical Law And Ethics
up: 20.1
Date: 2026-03-03
Time: 15:00
video link:
---
### **Juvenile Justice (Care and Protection of Children) Act**

The **Juvenile Justice (Care and Protection of Children) Act, 2000** is a specialized legal framework designed with the primary aim of providing care, protection, development, and rehabilitation to delinquent juveniles rather than subjecting them to traditional punitive measures. 

#### **Key Definitions**
*   **Juvenile**: A "juvenile" or "child" is legally defined as a person (boy or girl) who has *not completed their eighteenth year of age*. 
*   **Juvenile in conflict with law**: This refers to a juvenile who is alleged to have committed an offence and had not completed 18 years of age on the date the commission of the offence occurred.

---

### **Juvenile Justice Board (JJB)**
Offences committed by juveniles are not tried in regular courts but are handled by a specialized board.
*   **Composition**: The board consists of a Judicial Magistrate of the First Class (or Metropolitan Magistrate) who acts as the **Principal Magistrate**, alongside **two social workers**.
*   **Mandatory Inclusion**: Out of the two social workers, *at least one must be a woman*. 
*   **Presiding Officer**: Juvenile courts are usually presided over by a First Class Woman Magistrate.

---

### **Orders Passed by the Juvenile Justice Board**
When a juvenile is found guilty of an offence, the board exercises its powers to reform the individual. 

**Mnemonic to remember the orders passed by the JJB:**
> **A**ll **C**hildren **G**et **P**robation **F**or **S**tealing

*   **A** - **Advice/Admonition**: The board may simply let the juvenile go home after providing advice, admonition, and adequate counseling to both the juvenile and the parents/guardians.
*   **C** - **Community service**: The juvenile may be ordered to perform mandatory community service.
*   **G** - **Group counseling**: The board may order the juvenile to participate in group counseling sessions.
*   **P** - **Probation of good conduct**: The juvenile can be released on probation and placed under the care of a parent, guardian, or a fit institution. A bond (with or without surety) is executed ensuring good behavior and well-being for a period *not exceeding 3 years*.
*   **F** - **Fine**: A fine may be imposed, which is to be paid either by the parent or by the juvenile themselves (if the juvenile is over 14 years of age and earns money).
*   **S** - **Special home**: The board may make an order directing the juvenile to be sent to a special home (reformatory school, formerly known as a **Borstal school**) for a period of 3 years or until they become a major.

---

### **Medicolegal Aspects & Penal Restrictions**
*   **Strict Prohibition on Capital Punishment**: Under no circumstances shall a juvenile in conflict with the law be sentenced to *death* or *life imprisonment*.
*   **No Standard Prison**: A juvenile cannot be committed to a standard prison or retained in any facility that lacks the proper provisions for rehabilitation.
*   **Heinous Crimes & Age Amendments**: While the standard age is 18, recent proposals and amendments empower the Board to evaluate juveniles between **16 to 18 years of age** who are involved in heinous crimes (such as rape). Depending on the evaluation, they may either be sent to an observation home or tried as adults in a regular court. 
*   **Spill-over of Sentence**: If a juvenile is found guilty of a heinous offence and ordered to serve a 3-year term, they are *not* automatically allowed to go free simply because they attain the age of majority (18 years) during the sentence. They must still complete the remainder of their 3-year sentence, which will spill over into their adulthood.

---
### **Medicolegal Importance of 7 Years of Age** #age7

*   **Absolute [[Criminal Responsibility]] Immunity (*Doli Incapax*)**: Under Section 82 IPC (corresponding to **Section 20 BNS**), nothing is considered an offence if it is done by a child *under seven years of age*. The law conclusively presumes that a child under 7 lacks the mental capacity(*mens rea*) to understand the consequences of their actions.
*   **Onset of Mixed Dentition**: At about 6 to 7 years of age, the first permanent teeth (first permanent molars) erupt behind the temporary teeth, marking the beginning of the "mixed dentition" phase where both deciduous and permanent teeth are present in the jaw.
*   **Bone Ossification**: The ischiopubic rami of the hip bone typically fuse at around 7 years of age.

---

### **Medicolegal Importance of 12 Years of Age** #age12

*   **Partial Criminal Responsibility Ends**: Under Section 83 IPC (**Section 21 BNS**), a child between 7 and 12 years is held criminally responsible *only if* the court deems they have attained "sufficient mental maturity" to understand the nature and consequences of their conduct. Once an individual crosses 12 years, they are *fully criminally liable* for all acts. 
*   **Medical Consent**: Under Section 89 IPC (**Section 27 BNS**), a child under 12 years *cannot* give valid consent to suffer any harm from an act done in good faith (such as medical treatment). Consent *must* legally come from the parents or guardian. 
    *   *Note:* A child above 12 years is legally capable of giving valid consent for routine physical medical examinations, though invasive diagnostic procedures and major surgeries still require the individual to be 18 years of age.
*   **Judicial Oath**: A child below 12 years of age is *not required* to take a formal judicial oath before testifying as a witness in a court of law.
*   **Indian Railways Act**: If a child under 12 years is found guilty of maliciously wrecking a train or endangering the safety of passengers, they are not imprisoned; instead, their father or guardian is forced to execute a bond ensuring the child's future good conduct.
*   **End of Mixed Dentition**: By the end of 12 years of age, the period of mixed dentition concludes. The individual typically has 24 teeth in their mouth, all of which are permanent (the deciduous canines and molars having been fully replaced).

---

### **Mnemonic to Remember the Importance of Age 12** 
> **C-O-R-D**
*   **C** - **<u>C</u>onsent**: Invalid below 12 (Parent/Guardian consent strictly required).
*   **O** - **<u>O</u>ath**: Not required in court for witnesses below 12.
*   **R** - **<u>R</u>esponsibility**: Partial criminal immunity ends at 12.
*   **D** - **<u>D</u>entition**: Mixed dentition phase ends at 12.

---

### **Summary Table: Ages 7 vs. 12**

| Feature                | Age 7                       | Age 12                          |
| :--------------------- | :-------------------------- | :------------------------------ |
| **Criminal Liability** | Absolute immunity ends at 7 | Partial immunity ends at 12     |
| **Medical Consent**    | Invalid                     | Valid for simple physical exams |
| **Judicial Oath**      | Not required                | Required                        |
| **Dentition Phase**    | Mixed dentition *begins*    | Mixed dentition *ends*          |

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
