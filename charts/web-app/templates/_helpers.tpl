{{- define "web-app.labels" -}}
app.kubernetes.io/name: {{ .name }}
app.kubernetes.io/part-of: {{ .root.Release.Name }}
{{- end }}

{{- define "web-app.podSecurity" -}}
automountServiceAccountToken: false
securityContext:
  runAsNonRoot: true
  seccompProfile: { type: RuntimeDefault }
{{- end }}

{{- define "web-app.containerSecurity" -}}
securityContext:
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
  capabilities: { drop: ["ALL"] }
{{- end }}

{{- define "web-app.env" -}}
{{- if .c.database }}
- name: DATABASE_URL
  valueFrom:
    secretKeyRef: { name: {{ .root.Release.Name }}-db-app, key: uri }
{{- end }}
{{- range $k, $v := .c.env }}
- name: {{ $k }}
  value: {{ $v | quote }}
{{- end }}
{{- end }}
