---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 431
---

# POSCO Act, 2012

### **<u>Protection of Children from Sexual Offences (POCSO) Act, 2012</u>**

Introduced by the Ministry of Women and Child Development, the POCSO Act was enacted to effectively address the heinous crimes of sexual abuse and sexual exploitation of children through unambiguous and stringent legal provisions. 

#### **Key Definitions & Principles**
*   **Child:** The Act defines a child as any person **below 18 years of age**.
*   **Core Principle:** The best interest and well-being of the child are of paramount importance at every stage to ensure healthy physical, emotional, intellectual, and social development.

#### **Classification of Sexual Offences**
The Act clearly defines and categorizes different forms of sexual abuse:
1.  **Penetrative sexual assault**
2.  **Non-penetrative sexual assault**
3.  **Sexual harassment**
4.  **Child pornography** 

**Aggravated Sexual Assault:** 
An assault is deemed "aggravated" and attracts harsher penalties under specific circumstances:
*   When the abused child is **mentally ill**.
*   When the abuse is committed by a person in a **position of trust or authority**, such as a family member, police officer, teacher, or *doctor*.

*Note: People who traffic children for sexual purposes are also punishable under the provisions relating to abetment in this Act*.

#### **Offences and Penalties**
The sections and corresponding punishments under the POCSO Act are explicitly detailed below:

| Offence Category | Offence Section | Prescribed Punishment | Punishment Section |
| :--- | :--- | :--- | :--- |
| **Penetrative sexual assault** | Section 3 | 7 years to Life imprisonment + Fine | Section 4 |
| **Aggravated penetrative sexual assault** | Section 5 | 10 years to Life imprisonment + Fine | Section 6 |
| **Sexual assault** | Section 7 | 3 to 5 years + Fine | Section 8 |
| **Aggravated sexual assault** | Section 9 | 5 to 7 years + Fine | Section 10 |
| **Sexual harassment** | Section 11 | 3 years + Fine | Section 12 |
| **Use of child for pornography** | Section 13 | 5 years + Fine | Section 14 |

> [!warning] Diagram Alert
> Flowchart classifying the forms of sexual offences under the POCSO Act (Penetrative, Non-penetrative, Harassment, and Pornography) linking to their respective sections and minimum punishments.

#### **Important Amendments**

**1. The Criminal Law Amendment Ordinance (2018):**
*   Minimum punishment for rape increased to **10 years**.
*   Rape of a girl aged < 16 years: Minimum **20 years** imprisonment.
*   Rape of a girl aged < 12 years: Minimum **20 years to a maximum of death penalty or life imprisonment**.
*   **No anticipatory bail** can be granted to a person accused of raping a girl under 16 years of age.
*   *Fast-track justice:* Investigation must be completed within 2 months, and appeals disposed of within 6 months.

**2. POCSO Amendment Act (2019):**
*   Penalizes the use of a child for pornographic purposes with a minimum of **5 years in jail**.
*   Penalizes the storage of pornographic material for commercial purposes with imprisonment up to 3 years, a fine, or both.

**3. POCSO Amendment Bill (2020):**
*   Proposes that child offenders between **15 and 18 years of age** be brought under the ambit of the POCSO Act and receive the same punishment as adults.

***

#### **💡 Mnemonic to Remember the Scope of POCSO**
**"PANS"** protects kids from Peter Pans (creeps):
*   **P** - **P**enetrative assault
*   **A** - **A**ggravated assault (by figures of trust/authority or against mentally ill)
*   **N** - **N**on-penetrative assault & harassment
*   **S** - **S**mut (Pornography)

***

#### **🩺 Clinical Relevance**
As healthcare professionals, doctors are legally recognized as individuals in a **position of trust and authority**. Consequently, any sexual misconduct by a doctor against a minor is automatically classified as **Aggravated Sexual Assault**. Furthermore, doctors are often the first point of contact for abused children; they are legally bound to strictly adhere to medico-legal examination protocols and fulfill mandatory reporting requirements to the police or child welfare committees to ensure the child's immediate safety and justice.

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
