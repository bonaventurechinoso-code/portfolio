/**
 * Portfolio Engine - Interactive React 18 Components with AJAX & Redis Telemetry
 * Provides client-side dynamic search/filter, asynchronous contact submissions,
 * interactive skills exploration, and real-time Redis cache observability.
 */

(function () {
  'use strict';

  if (!window.React || !window.ReactDOM) {
    console.warn('[React Engine] React or ReactDOM not loaded. Falling back to native DOM.');
    return;
  }

  const { useState, useEffect, useMemo, createElement: h } = window.React;

  // =========================================================================
  // 1. SYSTEM TELEMETRY COMPONENT (Redis Live Status & View Counter)
  // =========================================================================
  function SystemTelemetry(props) {
    const [telemetry, setTelemetry] = useState(props.initialTelemetry || {
      redis_connected: true,
      total_page_views: 1,
      engine: 'Flask + React 18 + Redis 8 + AJAX',
      active_cache: 'redis'
    });
    const [isSyncing, setIsSyncing] = useState(false);
    const [lastSync, setLastSync] = useState(new Date().toLocaleTimeString());

    const syncTelemetry = async () => {
      setIsSyncing(true);
      try {
        const response = await fetch('/api/stats', {
          headers: { 'X-Requested-With': 'XMLHttpRequest' }
        });
        if (response.ok) {
          const data = await response.json();
          setTelemetry(data);
          setLastSync(new Date().toLocaleTimeString());
        }
      } catch (err) {
        console.error('[AJAX] Telemetry sync failed:', err);
      } finally {
        setTimeout(() => setIsSyncing(false), 400);
      }
    };

    // Auto-poll Redis stats every 30 seconds
    useEffect(() => {
      const interval = setInterval(syncTelemetry, 30000);
      return () => clearInterval(interval);
    }, []);

    const isRedis = telemetry.redis_connected;

    return h('div', {
      className: 'inline-flex flex-wrap items-center gap-2 sm:gap-3 p-2 px-3 sm:px-4 rounded-xl bg-surface-container border border-outline-variant/80 text-xs font-code-block shadow-md'
    }, [
      // Redis Status indicator
      h('div', { key: 'redis-status', className: 'flex items-center gap-1.5' }, [
        h('span', {
          className: `size-2 rounded-full ${isRedis ? 'bg-emerald-400 animate-pulse' : 'bg-amber-400'}`
        }),
        h('span', { className: 'text-white font-semibold' },
          isRedis ? 'Redis Active' : 'Cache Fallback'
        )
      ]),

      h('span', { key: 'sep1', className: 'text-outline hidden sm:inline' }, '·'),

      // Live Views Counter
      h('div', { key: 'views', className: 'flex items-center gap-1 text-on-surface-variant' }, [
        h('span', { className: 'material-symbols-outlined text-sm text-primary' }, 'visibility'),
        h('span', null, 'Live Views:'),
        h('span', { className: 'text-white font-bold font-mono' }, telemetry.total_page_views || 1)
      ]),

      h('span', { key: 'sep2', className: 'text-outline hidden sm:inline' }, '·'),

      // Stack badge
      h('span', { key: 'stack', className: 'hidden md:inline text-primary text-[11px]' },
        'React 18 + AJAX + Redis'
      ),

      // Sync button
      h('button', {
        key: 'sync-btn',
        onClick: syncTelemetry,
        disabled: isSyncing,
        title: `Last updated ${lastSync}. Click to refresh via AJAX.`,
        className: 'ml-auto flex items-center gap-1 px-2 py-0.5 rounded bg-surface-container-high hover:bg-slate-700 text-on-surface hover:text-white transition-colors cursor-pointer text-[10px]'
      }, [
        h('span', {
          className: `material-symbols-outlined text-[13px] ${isSyncing ? 'animate-spin text-primary' : ''}`
        }, 'sync'),
        h('span', null, isSyncing ? 'Syncing...' : 'Sync')
      ])
    ]);
  }

  // =========================================================================
  // 2. INTERACTIVE SKILLS MATRIX (React Filtering & Dynamic Search)
  // =========================================================================
  function SkillsMatrix(props) {
    const [skillsTiers, setSkillsTiers] = useState(props.initialSkills || []);
    const [searchQuery, setSearchQuery] = useState('');
    const [activeTier, setActiveTier] = useState('ALL');

    const totalSkillsCount = useMemo(() => {
      return skillsTiers.reduce((acc, t) => acc + (t.skills ? t.skills.length : 0), 0);
    }, [skillsTiers]);

    const filteredTiers = useMemo(() => {
      const q = searchQuery.toLowerCase().trim();
      return skillsTiers.map(tier => {
        const matchesCategory =
          activeTier === 'ALL' ||
          (activeTier === 'FRONTEND' && tier.id === 'frontend') ||
          (activeTier === 'BACKEND' && tier.id === 'backend') ||
          (activeTier === 'DEVOPS' && tier.id === 'devops');

        if (!matchesCategory) {
          return null;
        }

        const filteredSkills = (tier.skills || []).filter(skill => {
          return !q || skill.toLowerCase().includes(q);
        });

        if (q && filteredSkills.length === 0) {
          return null;
        }

        return {
          ...tier,
          skills: filteredSkills
        };
      }).filter(Boolean);
    }, [skillsTiers, searchQuery, activeTier]);

    return h('div', { className: 'flex flex-col gap-6' }, [
      // Controls: Search & Category Pills
      h('div', {
        key: 'skills-controls',
        className: 'flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-4 p-4 rounded-xl bg-surface-container border border-outline-variant/70 shadow-sm'
      }, [
        // Search Input
        h('div', { className: 'relative flex-1 max-w-md' }, [
          h('span', {
            className: 'material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-outline text-lg pointer-events-none'
          }, 'filter_alt'),
          h('input', {
            type: 'text',
            value: searchQuery,
            onChange: e => setSearchQuery(e.target.value),
            placeholder: 'Filter competencies (e.g. React, Python, Docker, SQL)...',
            className: 'w-full bg-surface-container-low border border-outline-variant focus:border-primary focus:ring-1 focus:ring-primary rounded-lg pl-10 pr-9 py-2 text-xs font-code-block text-white placeholder-outline transition-all outline-none'
          }),
          searchQuery && h('button', {
            type: 'button',
            onClick: () => setSearchQuery(''),
            className: 'absolute right-2.5 top-1/2 -translate-y-1/2 text-outline hover:text-white text-xs'
          }, '✕')
        ]),

        // Tier Filter Pills
        h('div', { className: 'flex flex-wrap items-center gap-2 text-xs font-code-block' }, [
          h('button', {
            key: 'tier-all',
            onClick: () => setActiveTier('ALL'),
            className: `px-3 py-1.5 rounded-lg transition-all ${activeTier === 'ALL' ? 'bg-indigo-600 text-white font-semibold shadow' : 'bg-surface-container-low text-on-surface-variant hover:text-white border border-outline-variant'}`
          }, `All (${totalSkillsCount})`),
          h('button', {
            key: 'tier-fe',
            onClick: () => setActiveTier('FRONTEND'),
            className: `px-3 py-1.5 rounded-lg transition-all ${activeTier === 'FRONTEND' ? 'bg-indigo-600 text-white font-semibold shadow' : 'bg-surface-container-low text-on-surface-variant hover:text-white border border-outline-variant'}`
          }, 'Frontend'),
          h('button', {
            key: 'tier-be',
            onClick: () => setActiveTier('BACKEND'),
            className: `px-3 py-1.5 rounded-lg transition-all ${activeTier === 'BACKEND' ? 'bg-indigo-600 text-white font-semibold shadow' : 'bg-surface-container-low text-on-surface-variant hover:text-white border border-outline-variant'}`
          }, 'Backend & Data'),
          h('button', {
            key: 'tier-ops',
            onClick: () => setActiveTier('DEVOPS'),
            className: `px-3 py-1.5 rounded-lg transition-all ${activeTier === 'DEVOPS' ? 'bg-indigo-600 text-white font-semibold shadow' : 'bg-surface-container-low text-on-surface-variant hover:text-white border border-outline-variant'}`
          }, 'DevOps')
        ])
      ]),

      // Grid of Skill Cards
      filteredTiers.length === 0
        ? h('div', {
            key: 'empty-skills',
            className: 'p-8 text-center rounded-xl border border-outline-variant bg-surface-container-low flex flex-col items-center justify-center gap-2'
          }, [
            h('span', { className: 'material-symbols-outlined text-3xl text-outline' }, 'search_off'),
            h('p', { className: 'text-sm font-semibold text-white' }, `No skills match "${searchQuery}"`),
            h('button', {
              onClick: () => { setSearchQuery(''); setActiveTier('ALL'); },
              className: 'text-xs text-primary font-code-block hover:underline'
            }, 'Reset Filter')
          ])
        : h('div', {
            key: 'skills-grid',
            className: 'grid grid-cols-1 md:grid-cols-3 gap-6'
          }, filteredTiers.map(tier => {
            return h('div', {
              key: tier.id,
              className: 'rounded-xl border border-outline-variant bg-surface-container-low p-6 flex flex-col justify-between gap-6 hover:border-outline transition-colors'
            }, [
              h('div', { className: 'flex flex-col gap-4' }, [
                // Header
                h('div', { className: 'flex items-center justify-between border-b border-outline-variant/60 pb-4' }, [
                  h('div', { className: 'flex items-center gap-3' }, [
                    h('div', { className: 'size-9 rounded bg-surface-container flex items-center justify-center text-primary-container' }, [
                      h('span', { className: 'material-symbols-outlined text-lg' }, tier.icon || 'code')
                    ]),
                    h('div', null, [
                      h('h3', { className: 'text-base font-bold text-white leading-none mb-1' }, tier.category),
                      h('p', { className: 'text-xs text-on-surface-variant font-code-block' }, tier.subtitle)
                    ])
                  ]),
                  h('span', {
                    className: 'px-2 py-0.5 rounded text-[10px] font-code-block font-semibold bg-surface-container text-outline border border-outline-variant'
                  }, `${tier.skills.length} skills`)
                ]),

                // Skills Badges
                h('div', { className: 'flex flex-wrap gap-2 pt-2' },
                  tier.skills.map((skill, sIdx) => {
                    const isMatched = searchQuery && skill.toLowerCase().includes(searchQuery.toLowerCase().trim());
                    return h('span', {
                      key: sIdx,
                      className: `inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-code-block transition-all ${
                        isMatched
                          ? 'bg-indigo-600/30 text-white border border-indigo-400 font-semibold shadow-sm'
                          : 'bg-surface-container text-on-surface border border-outline-variant/60 hover:border-primary-container hover:text-white'
                      }`
                    }, [
                      h('span', { className: `size-1.5 rounded-full ${isMatched ? 'bg-indigo-400' : 'bg-primary-container'}` }),
                      h('span', null, skill)
                    ]);
                  })
                )
              ])
            ]);
          }))
    ]);
  }

  // =========================================================================
  // 3. INTERACTIVE PROJECT EXPLORER (React Filtering & AJAX Data)
  // =========================================================================
  function ProjectExplorer(props) {
    const [projects, setProjects] = useState(props.initialProjects || []);
    const [searchQuery, setSearchQuery] = useState('');
    const [selectedFilter, setSelectedFilter] = useState('ALL');

    // Filter projects dynamically
    const filteredProjects = useMemo(() => {
      return projects.filter(p => {
        const matchesCategory =
          selectedFilter === 'ALL' ||
          (selectedFilter === 'ERP' && (p.id === 'school-erp' || p.title.includes('ERP') || JSON.stringify(p.specs).includes('Next.js') || JSON.stringify(p.specs).includes('Prisma'))) ||
          (selectedFilter === 'WEB' && (p.id === 'bcm-portfolio' || p.title.includes('Portfolio') || JSON.stringify(p.specs).includes('Python') || JSON.stringify(p.specs).includes('Flask')));

        const q = searchQuery.toLowerCase().trim();
        const matchesSearch =
          !q ||
          p.title.toLowerCase().includes(q) ||
          p.description.toLowerCase().includes(q) ||
          (p.specs && p.specs.some(s => s.value.toLowerCase().includes(q) || s.label.toLowerCase().includes(q)));

        return matchesCategory && matchesSearch;
      });
    }, [projects, searchQuery, selectedFilter]);

    return h('div', { className: 'flex flex-col gap-6' }, [
      // Control bar: Search Input + Category Tabs
      h('div', {
        key: 'controls',
        className: 'flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-4 p-4 rounded-xl bg-surface-container border border-outline-variant/70 shadow-sm'
      }, [
        // Search Input
        h('div', { className: 'relative flex-1 max-w-md' }, [
          h('span', {
            className: 'material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-outline text-lg pointer-events-none'
          }, 'search'),
          h('input', {
            type: 'text',
            value: searchQuery,
            onChange: e => setSearchQuery(e.target.value),
            placeholder: 'Search architecture, stack (e.g. ERP, Next.js, Python)...',
            className: 'w-full bg-surface-container-low border border-outline-variant focus:border-primary focus:ring-1 focus:ring-primary rounded-lg pl-10 pr-9 py-2 text-xs font-code-block text-white placeholder-outline transition-all outline-none'
          }),
          searchQuery && h('button', {
            type: 'button',
            onClick: () => setSearchQuery(''),
            className: 'absolute right-2.5 top-1/2 -translate-y-1/2 text-outline hover:text-white text-xs'
          }, '✕')
        ]),

        // Filter Pills
        h('div', { className: 'flex flex-wrap items-center gap-2 text-xs font-code-block' }, [
          h('button', {
            key: 'filter-all',
            onClick: () => setSelectedFilter('ALL'),
            className: `px-3 py-1.5 rounded-lg transition-all ${selectedFilter === 'ALL' ? 'bg-indigo-600 text-white font-semibold shadow' : 'bg-surface-container-low text-on-surface-variant hover:text-white border border-outline-variant'}`
          }, `All Systems (${projects.length})`),
          h('button', {
            key: 'filter-erp',
            onClick: () => setSelectedFilter('ERP'),
            className: `px-3 py-1.5 rounded-lg transition-all ${selectedFilter === 'ERP' ? 'bg-indigo-600 text-white font-semibold shadow' : 'bg-surface-container-low text-on-surface-variant hover:text-white border border-outline-variant'}`
          }, 'Multi-Tenant ERP'),
          h('button', {
            key: 'filter-web',
            onClick: () => setSelectedFilter('WEB'),
            className: `px-3 py-1.5 rounded-lg transition-all ${selectedFilter === 'WEB' ? 'bg-indigo-600 text-white font-semibold shadow' : 'bg-surface-container-low text-on-surface-variant hover:text-white border border-outline-variant'}`
          }, 'Full-Stack / React')
        ])
      ]),

      // Projects Grid
      filteredProjects.length === 0
        ? h('div', {
            key: 'empty',
            className: 'p-12 text-center rounded-xl border border-outline-variant bg-surface-container-low flex flex-col items-center justify-center gap-3'
          }, [
            h('span', { className: 'material-symbols-outlined text-4xl text-outline' }, 'search_off'),
            h('p', { className: 'text-sm font-semibold text-white' }, 'No architecture matched your search.'),
            h('button', {
              onClick: () => { setSearchQuery(''); setSelectedFilter('ALL'); },
              className: 'text-xs text-primary font-code-block hover:underline'
            }, 'Reset Filters')
          ])
        : h('div', {
            key: 'grid',
            className: 'grid grid-cols-1 md:grid-cols-2 gap-8'
          }, filteredProjects.map(project => {
            return h('article', {
              key: project.id,
              className: 'rounded-xl border border-outline-variant bg-surface-container-low overflow-hidden flex flex-col justify-between group hover:border-primary-container transition-all shadow-sm'
            }, [
              // Project Image & Badge
              h('div', { className: 'relative aspect-video w-full overflow-hidden bg-surface-container border-b border-outline-variant' }, [
                h('img', {
                  src: `/static/${project.image}`,
                  alt: project.title,
                  className: 'w-full h-full object-cover group-hover:scale-105 transition-transform duration-500',
                  loading: 'lazy',
                  onError: e => {
                    e.target.onerror = null;
                    e.target.src = '/static/images/project-portal.jpg';
                  }
                }),
                h('div', { className: 'absolute top-3 left-3' }, [
                  h('span', {
                    className: 'px-2.5 py-1 rounded text-[11px] font-code-block font-semibold bg-surface-container-highest/90 text-primary border border-primary/20 backdrop-blur-sm'
                  }, project.badge)
                ])
              ]),

              // Card Body
              h('div', { className: 'p-6 flex flex-col gap-5 flex-grow justify-between' }, [
                h('div', { className: 'flex flex-col gap-3' }, [
                  h('h3', { className: 'text-lg sm:text-xl font-bold text-white group-hover:text-primary transition-colors leading-snug' },
                    project.title
                  ),
                  h('p', { className: 'text-xs sm:text-sm text-on-surface-variant leading-relaxed' },
                    project.description
                  )
                ]),

                // Specs Grid
                h('div', { className: 'grid grid-cols-1 gap-2 pt-4 border-t border-outline-variant/60 font-code-block text-xs' },
                  (project.specs || []).map((spec, sIdx) => {
                    return h('div', { key: sIdx, className: 'flex items-center justify-between text-on-surface-variant' }, [
                      h('span', { className: 'text-outline text-[11px]' }, `${spec.label}:`),
                      h('span', { className: 'text-white font-medium' }, spec.value)
                    ]);
                  })
                ),

                // Action Buttons
                h('div', { className: 'flex flex-col sm:flex-row items-stretch sm:items-center gap-3 pt-3' }, [
                  h('a', {
                    href: project.demo_url,
                    target: project.demo_url && project.demo_url.startsWith('http') ? '_blank' : undefined,
                    rel: project.demo_url && project.demo_url.startsWith('http') ? 'noopener noreferrer' : undefined,
                    className: 'w-full sm:flex-1 inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-lg bg-indigo-600 text-white font-semibold text-sm tracking-wide transition-all duration-200 ease-in-out hover:bg-indigo-500 hover:-translate-y-0.5 hover:shadow-lg hover:shadow-indigo-500/25 active:translate-y-0 focus:outline-none focus:ring-2 focus:ring-indigo-400 focus:ring-offset-2 focus:ring-offset-slate-950'
                  }, [
                    h('span', { className: 'material-symbols-outlined text-base' }, 'rocket_launch'),
                    h('span', null, project.demo_label || 'LIVE DEMO')
                  ]),

                  project.source_url && h('a', {
                    href: project.source_url,
                    target: '_blank',
                    rel: 'noopener noreferrer',
                    className: 'w-full sm:w-auto inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-lg bg-slate-800/80 text-slate-200 border border-slate-700 font-semibold text-sm tracking-wide transition-all duration-200 ease-in-out hover:bg-slate-700 hover:text-white hover:border-slate-500 hover:-translate-y-0.5 active:translate-y-0 focus:outline-none focus:ring-2 focus:ring-slate-500 focus:ring-offset-2 focus:ring-offset-slate-950'
                  }, [
                    h('span', { className: 'material-symbols-outlined text-base' }, 'code'),
                    h('span', null, 'Source Code')
                  ])
                ])
              ])
            ]);
          }))
    ]);
  }

  // =========================================================================
  // 4. INTERACTIVE CONTACT FORM (React State + AJAX + Redis Rate-Limit)
  // =========================================================================
  function InteractiveContactForm() {
    const [formData, setFormData] = useState({
      name: '',
      email: '',
      subject: '',
      message: ''
    });
    const [isSubmitting, setIsSubmitting] = useState(false);
    const [status, setStatus] = useState({ type: null, message: '' }); // type: 'success' | 'error' | null

    const handleChange = e => {
      const { name, value } = e.target;
      setFormData(prev => ({ ...prev, [name]: value }));
      if (status.type) setStatus({ type: null, message: '' });
    };

    const [copiedEmail, setCopiedEmail] = useState(false);

    const handleCopyEmail = () => {
      const email = 'bonaventure.chinoso@gmail.com';
      if (navigator.clipboard) {
        navigator.clipboard.writeText(email).then(() => {
          setCopiedEmail(true);
          setTimeout(() => setCopiedEmail(false), 2500);
        }).catch(() => {
          setCopiedEmail(true);
          setTimeout(() => setCopiedEmail(false), 2500);
        });
      } else {
        setCopiedEmail(true);
        setTimeout(() => setCopiedEmail(false), 2500);
      }
    };

    const handleSubmit = async e => {
      e.preventDefault();

      // Client validation
      if (!formData.name.trim() || !formData.email.trim() || !formData.message.trim()) {
        setStatus({ type: 'error', message: 'All fields marked with an asterisk (*) are required.' });
        return;
      }

      if (!formData.email.includes('@') || !formData.email.includes('.')) {
        setStatus({ type: 'error', message: 'Please enter a valid email address.' });
        return;
      }

      setIsSubmitting(true);
      setStatus({ type: null, message: '' });

      try {
        let response = await fetch('/api/contact', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'X-Requested-With': 'XMLHttpRequest'
          },
          body: JSON.stringify(formData)
        });

        // Fallback to /contact if /api/contact is unavailable
        if (!response.ok && response.status === 404) {
          response = await fetch('/contact', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              'X-Requested-With': 'XMLHttpRequest'
            },
            body: JSON.stringify(formData)
          });
        }

        const contentType = response.headers.get('content-type') || '';
        let data = null;
        if (contentType.includes('application/json')) {
          data = await response.json();
        } else {
          const text = await response.text();
          if (response.ok && (text.includes('Message Sent') || text.includes('success'))) {
            data = { success: true, message: 'Message delivered successfully!' };
          }
        }

        if (data && data.success && data.email_dispatched) {
          setStatus({
            type: 'success',
            message: data.message || 'Message Delivered to Inbox!'
          });
          setFormData({ name: '', email: '', subject: '', message: '' });
        } else if (data && data.email_dispatched === false) {
          setStatus({
            type: 'action_required',
            message: data.message || 'Direct transmission required',
            notice: data.notice || 'Your message was saved to server memory, but automated email dispatch is pending provider credentials on this host.',
            gmail_url: data.gmail_url,
            mailto_url: data.mailto_url,
            senderName: formData.name,
            senderEmail: formData.email,
            subject: formData.subject,
            userMessage: formData.message
          });
        } else if (data && data.success) {
          setStatus({
            type: 'success',
            message: data.message || 'Message Delivered Successfully!'
          });
          setFormData({ name: '', email: '', subject: '', message: '' });
        } else {
          setStatus({
            type: 'error',
            message: (data && data.error) ? data.error : 'Failed to deliver message. You can also email directly at bonaventure.chinoso@gmail.com'
          });
        }
      } catch (err) {
        console.error('[Contact Error]:', err);
        setStatus({
          type: 'error',
          message: 'Transmission interrupted. Please email directly at bonaventure.chinoso@gmail.com'
        });
      } finally {
        setIsSubmitting(false);
      }
    };

    return h('div', {
      className: 'rounded-xl border border-outline-variant bg-surface-container-low p-4 sm:p-8 flex flex-col gap-6 shadow-sm w-full'
    }, [
      // Card Header
      h('div', {
        key: 'header',
        className: 'flex items-center justify-between border-b border-outline-variant/60 pb-4'
      }, [
        h('h3', { className: 'text-lg font-bold text-white flex items-center gap-2' }, [
          h('span', { className: 'material-symbols-outlined text-primary' }, 'outgoing_mail'),
          h('span', null, 'Send Direct Message')
        ]),
        h('span', {
          className: 'text-[11px] font-code-block px-2.5 py-1 rounded bg-surface-container text-primary border border-outline-variant'
        }, 'Direct Communication')
      ]),

      // Success Notification Card (Delivered directly to Inbox via provider)
      status.type === 'success' && h('div', {
        key: 'success-alert',
        className: 'p-5 rounded-xl bg-emerald-950/80 border border-emerald-500/50 text-emerald-200 flex flex-col gap-3 shadow-lg'
      }, [
        h('div', { className: 'flex items-center gap-2 text-sm font-semibold font-code-block text-white' }, [
          h('span', { className: 'material-symbols-outlined text-emerald-400 text-xl' }, 'check_circle'),
          h('span', null, status.message || 'Message Delivered to Inbox!')
        ]),
        h('p', { className: 'text-xs text-emerald-200/90 leading-relaxed' },
          'Thank you for reaching out! Your message has been sent directly to Bonaventure Chinonso Mabia. You can expect a response within 24 hours.'
        ),
        h('div', { className: 'flex flex-wrap items-center gap-2.5 pt-2' }, [
          h('button', {
            type: 'button',
            onClick: () => setStatus({ type: null, message: '' }),
            className: 'px-4 py-2 rounded-lg bg-emerald-900/80 hover:bg-emerald-800 text-white text-xs font-code-block font-semibold transition-colors cursor-pointer'
          }, 'Send Another Message'),
          h('a', {
            href: 'mailto:bonaventure.chinoso@gmail.com',
            className: 'inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg bg-surface-container hover:bg-slate-700 text-slate-200 border border-outline-variant text-xs font-code-block transition-colors'
          }, [
            h('span', { className: 'material-symbols-outlined text-sm text-primary' }, 'mail'),
            h('span', null, 'Open Email Client')
          ])
        ])
      ]),

      // Action Required Card (Honest, Helpful, One-Click Delivery when automated provider is pending)
      status.type === 'action_required' && h('div', {
        key: 'action-alert',
        className: 'p-5 rounded-xl bg-amber-950/70 border border-amber-500/50 text-amber-200 flex flex-col gap-3 shadow-lg'
      }, [
        h('div', { className: 'flex items-center gap-2 text-sm font-semibold font-code-block text-amber-300' }, [
          h('span', { className: 'material-symbols-outlined text-amber-400 text-xl' }, 'mark_email_unread'),
          h('span', null, 'Inquiry Logged — Send Directly to Inbox')
        ]),
        h('p', { className: 'text-xs text-amber-200/90 leading-relaxed' },
          status.notice || 'Your message has been recorded in the server log. To ensure Bonaventure receives it immediately in his personal inbox, please send it using either of the 1-click options below:'
        ),
        h('div', { className: 'flex flex-wrap items-center gap-2.5 pt-2' }, [
          status.gmail_url && h('a', {
            href: status.gmail_url,
            target: '_blank',
            rel: 'noopener noreferrer',
            className: 'inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-code-block font-semibold shadow-md transition-all'
          }, [
            h('span', { className: 'material-symbols-outlined text-sm' }, 'open_in_new'),
            h('span', null, 'Send via Gmail (Prefilled)')
          ]),
          status.mailto_url && h('a', {
            href: status.mailto_url,
            className: 'inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg bg-surface-container hover:bg-slate-700 text-slate-200 border border-outline-variant text-xs font-code-block transition-colors'
          }, [
            h('span', { className: 'material-symbols-outlined text-sm text-primary' }, 'mail'),
            h('span', null, 'Send via Email App')
          ]),
          h('button', {
            type: 'button',
            onClick: () => {
              var fullMsg = `From: ${status.senderName || ''} (${status.senderEmail || ''})\nSubject: ${status.subject || ''}\n\n${status.userMessage || ''}`;
              if (navigator.clipboard) {
                navigator.clipboard.writeText(fullMsg);
              }
              alert('Message copied to clipboard!');
            },
            className: 'inline-flex items-center gap-1.5 px-3 py-2 rounded-lg bg-surface-container hover:bg-slate-700 text-slate-300 border border-outline-variant text-xs font-code-block transition-colors cursor-pointer'
          }, [
            h('span', { className: 'material-symbols-outlined text-xs' }, 'content_copy'),
            h('span', null, 'Copy Message')
          ]),
          h('button', {
            type: 'button',
            onClick: () => setStatus({ type: null, message: '' }),
            className: 'text-xs text-amber-400/80 hover:text-amber-200 font-code-block underline ml-auto cursor-pointer'
          }, 'Dismiss')
        ])
      ]),

      // Error Notification Card
      status.type === 'error' && h('div', {
        key: 'error-alert',
        className: 'p-3.5 rounded-xl bg-red-950/80 border border-red-500/50 text-red-200 flex items-center justify-between gap-3 text-xs font-code-block shadow-md'
      }, [
        h('div', { className: 'flex items-center gap-2' }, [
          h('span', { className: 'material-symbols-outlined text-red-400 text-base' }, 'error'),
          h('span', null, status.message)
        ]),
        h('button', {
          type: 'button',
          onClick: () => setStatus({ type: null, message: '' }),
          className: 'text-red-400 hover:text-white cursor-pointer'
        }, '✕')
      ]),

      // Contact Form
      h('form', {
        key: 'form',
        onSubmit: handleSubmit,
        className: 'flex flex-col gap-4'
      }, [
        // Name & Email
        h('div', { className: 'grid grid-cols-1 sm:grid-cols-2 gap-4' }, [
          h('div', { className: 'flex flex-col gap-1.5' }, [
            h('label', { htmlFor: 'react_fullName', className: 'text-xs font-code-block text-on-surface-variant' },
              'Full Name *'
            ),
            h('input', {
              id: 'react_fullName',
              name: 'name',
              type: 'text',
              required: true,
              value: formData.name,
              onChange: handleChange,
              placeholder: 'e.g. Alexander Vance',
              className: 'w-full bg-surface-container border border-outline-variant focus:border-primary focus:ring-1 focus:ring-primary rounded px-3.5 py-2.5 text-sm text-white placeholder-outline transition-colors outline-none'
            })
          ]),
          h('div', { className: 'flex flex-col gap-1.5' }, [
            h('label', { htmlFor: 'react_emailAddr', className: 'text-xs font-code-block text-on-surface-variant' },
              'Email Address *'
            ),
            h('input', {
              id: 'react_emailAddr',
              name: 'email',
              type: 'email',
              required: true,
              value: formData.email,
              onChange: handleChange,
              placeholder: 'alexander@company.com',
              className: 'w-full bg-surface-container border border-outline-variant focus:border-primary focus:ring-1 focus:ring-primary rounded px-3.5 py-2.5 text-sm text-white placeholder-outline transition-colors outline-none'
            })
          ])
        ]),

        // Subject
        h('div', { className: 'flex flex-col gap-1.5' }, [
          h('label', { htmlFor: 'react_subject', className: 'text-xs font-code-block text-on-surface-variant' },
            'Subject / Opportunity Scope'
          ),
          h('input', {
            id: 'react_subject',
            name: 'subject',
            type: 'text',
            value: formData.subject,
            onChange: handleChange,
            placeholder: 'Software Engineering Role / Technical Collaboration',
            className: 'w-full bg-surface-container border border-outline-variant focus:border-primary focus:ring-1 focus:ring-primary rounded px-3.5 py-2.5 text-sm text-white placeholder-outline transition-colors outline-none'
          })
        ]),

        // Message body with character count
        h('div', { className: 'flex flex-col gap-1.5' }, [
          h('div', { className: 'flex items-center justify-between text-xs font-code-block text-on-surface-variant' }, [
            h('label', { htmlFor: 'react_messageBody' }, 'Project or Position Details *'),
            h('span', { className: 'text-[11px] text-outline' }, `${formData.message.length} chars`)
          ]),
          h('textarea', {
            id: 'react_messageBody',
            name: 'message',
            required: true,
            rows: 4,
            value: formData.message,
            onChange: handleChange,
            placeholder: 'Please outline the engineering scope, tech stack, or team role...',
            className: 'w-full bg-surface-container border border-outline-variant focus:border-primary focus:ring-1 focus:ring-primary rounded px-3.5 py-2.5 text-sm text-white placeholder-outline transition-colors outline-none resize-none'
          })
        ]),

        // Submit Button
        h('button', {
          type: 'submit',
          disabled: isSubmitting,
          className: 'mt-2 inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-lg bg-indigo-600 text-white font-semibold text-sm tracking-wide transition-all duration-200 ease-in-out hover:bg-indigo-500 hover:-translate-y-0.5 hover:shadow-lg hover:shadow-indigo-500/25 active:translate-y-0 focus:outline-none focus:ring-2 focus:ring-indigo-400 focus:ring-offset-2 focus:ring-offset-slate-950 cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed'
        }, [
          h('span', {
            className: `material-symbols-outlined text-base ${isSubmitting ? 'animate-spin' : ''}`
          }, isSubmitting ? 'progress_activity' : 'send'),
          h('span', null, isSubmitting ? 'Sending Message...' : 'Send Message')
        ]),

        // Direct Email Fallback & 1-Click Copy (Mobile & Desktop Responsive)
        h('div', {
          className: 'pt-3 border-t border-outline-variant/60 flex flex-wrap items-center justify-between gap-3 text-xs font-code-block text-on-surface-variant'
        }, [
          h('div', { className: 'flex items-center gap-2 min-w-0' }, [
            h('span', { className: 'material-symbols-outlined text-primary text-sm shrink-0' }, 'mail'),
            h('span', { className: 'shrink-0' }, 'Direct:'),
            h('a', {
              href: 'mailto:bonaventure.chinoso@gmail.com',
              className: 'text-primary hover:underline font-semibold break-all truncate'
            }, 'bonaventure.chinoso@gmail.com')
          ]),
          h('button', {
            type: 'button',
            onClick: handleCopyEmail,
            className: 'inline-flex items-center gap-1.5 px-2.5 py-1 rounded bg-surface-container hover:bg-slate-700 text-slate-200 border border-outline-variant text-[11px] transition-colors cursor-pointer shrink-0'
          }, [
            h('span', { className: 'material-symbols-outlined text-[13px]' }, copiedEmail ? 'check' : 'content_copy'),
            h('span', null, copiedEmail ? 'Copied!' : 'Copy Email')
          ])
        ])
      ])
    ]);
  }

  // =========================================================================
  // BOOTSTRAP: Mount React Components into DOM with safe lifecycle detection
  // =========================================================================
  function mountReactComponents() {
    // 1. Mount System Telemetry Widget (Hero)
    const telemetryContainer = document.getElementById('react-telemetry-root');
    if (telemetryContainer && !telemetryContainer.hasAttribute('data-react-mounted')) {
      telemetryContainer.setAttribute('data-react-mounted', 'true');
      const initialTelemetry = window.INITIAL_TELEMETRY || null;
      const root = window.ReactDOM.createRoot(telemetryContainer);
      root.render(h(SystemTelemetry, { initialTelemetry }));
    }

    // 2. Mount Interactive Skills Matrix
    const skillsContainer = document.getElementById('react-skills-root');
    if (skillsContainer && !skillsContainer.hasAttribute('data-react-mounted')) {
      skillsContainer.setAttribute('data-react-mounted', 'true');
      const initialSkills = window.INITIAL_SKILLS || [];
      const root = window.ReactDOM.createRoot(skillsContainer);
      root.render(h(SkillsMatrix, { initialSkills }));
      // Hide static fallback if present
      const skillsFallback = document.getElementById('skills-fallback');
      if (skillsFallback) skillsFallback.style.display = 'none';
    }

    // 3. Mount Interactive Project Explorer
    const projectsContainer = document.getElementById('react-projects-root');
    if (projectsContainer && !projectsContainer.hasAttribute('data-react-mounted')) {
      const initialProjects = (window.INITIAL_PROJECTS && window.INITIAL_PROJECTS.length > 0)
        ? window.INITIAL_PROJECTS
        : [];
      if (initialProjects.length > 0) {
        projectsContainer.setAttribute('data-react-mounted', 'true');
        const root = window.ReactDOM.createRoot(projectsContainer);
        root.render(h(ProjectExplorer, { initialProjects }));
        // Hide static fallback only once React successfully mounts with data
        const fallback = document.getElementById('projects-fallback');
        if (fallback) fallback.style.display = 'none';
      }
    }

    // 4. Mount Interactive AJAX Contact Form
    const contactContainer = document.getElementById('react-contact-root');
    if (contactContainer && !contactContainer.hasAttribute('data-react-mounted')) {
      contactContainer.setAttribute('data-react-mounted', 'true');
      const root = window.ReactDOM.createRoot(contactContainer);
      root.render(h(InteractiveContactForm));
      // Hide static fallback form
      const staticContainer = document.getElementById('staticContactContainer');
      if (staticContainer) staticContainer.style.display = 'none';
      const fallbackForm = document.getElementById('portfolioContactForm');
      if (fallbackForm && fallbackForm.parentElement) {
        fallbackForm.parentElement.style.display = 'none';
      }
    }
  }

  // Ensure mounting runs whether script executes before or after DOMContentLoaded
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountReactComponents);
  } else {
    mountReactComponents();
  }

})();
