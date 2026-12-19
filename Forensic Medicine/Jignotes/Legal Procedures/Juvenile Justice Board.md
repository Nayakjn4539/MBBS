---
status: pending
tags: []
subject: Forensic Medicine
topic: Legal Procedures
up: 2.1
Date: 2026-06-19
Time: 23:31
video link:
---
# Juvenile Justice Board (JJB)
**Definition and Core Aim** The **Juvenile Justice Board** is a specialized judicial body instituted under the _Juvenile Justice (Care and Protection of Children) Act, 2000_ to deal with underage offenders.

- **Juvenile:** Any person who has not completed 18 years of age.
- **Juvenile in conflict with the law:** A juvenile who is alleged to have committed an offence under the _Bharatiya Nyaya Sanhita (BNS)_ or _Indian Penal Code (IPC)_.
- **Primary Aim:** To provide care, protection, development, and rehabilitation to delinquent juveniles rather than subjecting them to traditional punitive measures.

### Composition of the Board
- The Board functions as a Bench possessing the powers of a **Judicial Magistrate of the First Class**.
- It consists of a Judicial Magistrate of the First Class (or Metropolitan Magistrate), designated as the _Principal Magistrate_. Traditionally, these juvenile courts are presided over by 1st class women magistrates.
- The Bench includes **two social workers**, out of whom at least **one must be a woman**.

### Powers and Orders Passed by the Board
Upon finding a juvenile guilty of an offence under the BNS/IPC, the JJB is empowered to pass reformative orders. The board may:
1. **Admonition:** Release the juvenile to go home after giving a strict warning, advice, and counseling to both the juvenile and their parents/guardians.
2. **Counseling:** Mandate that the juvenile participates in group counseling.
3. **Community Service:** Order the juvenile to perform mandatory community service.
4. **Fines:** Order the payment of a fine. This penalty is paid by the parents or by the juvenile _only if_ the juvenile is over 14 years of age and earns money independently.
5. **Probation:** Release the juvenile on probation of good conduct under the care of a parent, guardian, or a fit institution (after executing a bond, with or without surety) for a period not exceeding **3 years**.
6. **Special Home:** Direct the juvenile to be sent to a special home (formerly known as a reformatory school or _Borstal_) for a maximum period of **3 years**, or for the period until they become a major.

> **Mnemonic for JJB Orders:** **F**resh **C**arrots **P**revent **S**tupid **A**dolescents from **C**rying
> - **F**ine (if >14 and earning)
> - **C**ommunity service
> - **P**robation (up to 3 years)
> - **S**pecial home / Borstal (up to 3 years)
> - **A**dmonition & Warning
> - **C**ounseling (Group)

### Medicolegal Aspects
- **Prohibition of Harsh Punishments:** No juvenile in conflict with the law shall ever be sentenced to death or life imprisonment, nor can they be committed to a regular prison.
- **Rehabilitation Mandate:** A juvenile cannot be legally retained in any facility or place where there are no provisions for their rehabilitation.
- **Age and Heinous Crimes:** While the standard age for a juvenile is under 18 years, proposed amendments to the Act empower the JJB to evaluate juveniles aged **16–18 years** involved in heinous crimes (such as severe rape under BNS/IPC). The Board decides whether the offender should be sent to an observation home or tried as an adult in a regular court.
- **Protection Regardless of Adult Trial:** Even if a 16-18 year old is tried in a regular court for a heinous crime, they are still protected from being sentenced to death or life imprisonment.
- **Age-out Clause:** If a juvenile completes their 18th year while serving a sentence in a special home, they may still be required to finish the remainder of their mandated 3-year term, spilling beyond their date of majority.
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
